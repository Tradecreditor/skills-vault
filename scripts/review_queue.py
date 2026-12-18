#!/usr/bin/env python3
"""Jeff's review queue: the data behind the "Vault review" page, and the step that writes his decisions back.

  python3 scripts/review_queue.py build --out items.json
      Every wiki/pages and wiki/stars note with status: draft, and every skill whose vault_status is draft or
      reviewer-approved, newest first, as the JSON array the page loads (items.json beside its index.html).

  python3 scripts/review_queue.py apply decisions.json [--date YYYY-MM-DD]
      decisions.json is a list of {"slug", "kind": page|star|skill, "decision": approve|reject, "note"} objects,
      as the page's db collection `decisions` holds them. Approve: note status -> verified, skill vault_status ->
      verified. Reject: note status -> deprecated, skill vault_status -> deprecated, each with a deprecated_reason.
      The wiki/index.md status cell, the skills/README.md vault_status cell and one wiki/log.md line follow.
      Anything that is no longer draft (or, for a skill, no longer draft / reviewer-approved) is skipped, so a run
      can be repeated. Prints a JSON summary. Writes nothing outside the repository and never deletes a file.

The page itself lives in scripts/review-page/index.html; see the "Jeff's review page" paragraph in CLAUDE.md.
"""
import argparse
import datetime
import json
import re
import sys
from pathlib import Path

import yaml

SLUG = re.compile(r'^[A-Za-z0-9][A-Za-z0-9._-]*$')


def split(text):
    m = re.match(r'^---\n(.*?)\n---\n?(.*)$', text, re.S)
    return (yaml.safe_load(m.group(1)) or {}, m.group(2)) if m else ({}, text)


def sections(body):
    secs, cur, buf = {}, None, []
    for line in body.split('\n'):
        if line.startswith('## '):
            if cur:
                secs[cur] = '\n'.join(buf).strip()
            cur, buf = line[3:].strip(), []
        elif cur:
            buf.append(line)
    if cur:
        secs[cur] = '\n'.join(buf).strip()
    return secs


def pick(secs, name):
    return next((v for k, v in secs.items() if k.startswith(name)), '')


def cut(s, n):
    return s if len(s) <= n else s[:n].rsplit('\n', 1)[0] + '\n…'


def item_id(kind, slug):
    return kind + '_' + re.sub(r'[^A-Za-z0-9_-]', '_', slug)


def build(root):
    items = []
    for folder, kind in (('wiki/pages', 'page'), ('wiki/stars', 'star')):
        for f in sorted((root / folder).glob('*.md')):
            fm, body = split(f.read_text(encoding='utf-8'))
            if fm.get('status') != 'draft':
                continue
            secs = sections(body)
            tags = [str(t) for t in (fm.get('tags') or [])]
            typ = str(fm.get('type', ''))
            items.append(dict(
                id=item_id(kind, f.stem), slug=f.stem, kind=kind,
                group='repo' if typ == 'repo' else ('skill' if typ == 'skill' else 'post'),
                type=typ, title=str(fm.get('title', f.stem)), platform=str(fm.get('source_platform', '')),
                author=str(fm.get('author', '')), captured=str(fm.get('captured_at', ''))[:10],
                url=str(fm.get('source_url', '')), engagement=str(fm.get('engagement', '')),
                topic=next((t[6:] for t in tags if t.startswith('topic/')), ''),
                tags=[t for t in tags if not t.startswith('topic/')][:8],
                manual=bool(fm.get('needs_manual_text')), path=f'{folder}/{f.name}', status='draft',
                summary=cut(pick(secs, '摘要'), 1500), facts=cut(pick(secs, 'Key facts'), 3500),
                why=cut(pick(secs, '點解值得留意'), 1200)))
    for f in sorted((root / 'skills').glob('*/SKILL.md')):
        fm, body = split(f.read_text(encoding='utf-8'))
        md = fm.get('metadata') or {}
        status = str(md.get('vault_status', ''))
        if status not in ('draft', 'reviewer-approved'):
            continue
        name = f.parent.name
        items.append(dict(
            id=item_id('skill', name), slug=name, kind='skill', group='skill', type='skill', title=name,
            platform=str(md.get('source_platform', '')), author=str(md.get('author', '')),
            captured=str(md.get('captured_at', md.get('reviewed_at', '')))[:10], url=str(md.get('source_url', '')),
            engagement=str(md.get('engagement', '')), topic='', tags=[], manual=False,
            path=f'skills/{name}/SKILL.md', status=status, review=str(md.get('review_report', '')),
            summary=str(fm.get('description', '')), facts=cut(body.strip(), 2500), why=''))
    items.sort(key=lambda x: x['captured'], reverse=True)
    # one object per line; '<' escaped so the file is also safe inside a <script> block
    return '[\n' + ',\n'.join(json.dumps(i, ensure_ascii=False).replace('<', '\\u003c') for i in items) + '\n]\n'


def clean_note(note):
    note = ' '.join(str(note or '').split()).replace('"', "'")
    return note[:200]


def set_table_cell(path, first_cell, col, value):
    """Set column `col` (0-based) of the markdown table row whose first cell is `first_cell`. True if changed."""
    lines = path.read_text(encoding='utf-8').split('\n')
    for i, line in enumerate(lines):
        cells = line.split('|')
        if len(cells) > col + 2 and cells[1].strip() == first_cell:
            cells[col + 1] = f' {value} '
            lines[i] = '|'.join(cells)
            path.write_text('\n'.join(lines), encoding='utf-8')
            return True
    return False


def apply(root, decisions, date):
    done = {'approved': [], 'rejected': [], 'skipped': []}
    log = []
    for d in decisions:
        slug, kind, verdict = str(d.get('slug', '')), d.get('kind'), d.get('decision')
        if not SLUG.match(slug) or '..' in slug or kind not in ('page', 'star', 'skill') or verdict not in ('approve', 'reject'):
            done['skipped'].append({'slug': slug, 'why': 'bad entry'})
            continue
        note = clean_note(d.get('note'))
        reason = f'rejected by Jeff on the review page ({date})' + (f': {note}' if note else '')
        if kind == 'skill':
            path = root / 'skills' / slug / 'SKILL.md'
            if not path.is_file():
                done['skipped'].append({'slug': slug, 'why': 'no such skill'})
                continue
            text = path.read_text(encoding='utf-8')
            m = re.search(r'^(\s+)vault_status:\s*"?(draft|reviewer-approved)"?\s*$', text, re.M)
            if not m:
                done['skipped'].append({'slug': slug, 'why': 'not draft or reviewer-approved'})
                continue
            new = 'verified' if verdict == 'approve' else 'deprecated'
            repl = f'{m.group(1)}vault_status: "{new}"'
            if verdict == 'reject':
                repl += f'\n{m.group(1)}deprecated_reason: "{reason}"'
            path.write_text(text[:m.start()] + repl + text[m.end():], encoding='utf-8')
            set_table_cell(root / 'skills' / 'README.md', slug, 1, new)
            title, target = slug, f'skills/{slug}'
        else:
            path = root / ('wiki/pages' if kind == 'page' else 'wiki/stars') / f'{slug}.md'
            if not path.is_file():
                done['skipped'].append({'slug': slug, 'why': 'no such note'})
                continue
            text = path.read_text(encoding='utf-8')
            fm, _ = split(text)
            end = text.find('\n---', 4)
            head = text[:end]
            if fm.get('status') != 'draft' or head.count('\nstatus: draft') != 1:
                done['skipped'].append({'slug': slug, 'why': 'not draft'})
                continue
            new = 'verified' if verdict == 'approve' else 'deprecated'
            line = f'\nstatus: {new}' + (f'\ndeprecated_reason: "{reason}"' if verdict == 'reject' else '')
            path.write_text(head.replace('\nstatus: draft', line, 1) + text[end:], encoding='utf-8')
            set_table_cell(root / 'wiki' / 'index.md', slug, 5, new)
            title, target = str(fm.get('title', slug)).replace('|', '/'), slug
        if verdict == 'approve':
            log.append(f'## [{date}] review | {title} verified by Jeff | {target}')
            done['approved'].append(slug)
        else:
            log.append(f'## [{date}] deprecate | {title} | {target}')
            done['rejected'].append(slug)
    if log:
        lp = root / 'wiki' / 'log.md'
        text = lp.read_text(encoding='utf-8')
        lp.write_text(text + ('' if text.endswith('\n') else '\n') + '\n'.join(log) + '\n', encoding='utf-8')
    return done


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--root', default=str(Path(__file__).resolve().parent.parent))
    sub = ap.add_subparsers(dest='cmd', required=True)
    b = sub.add_parser('build')
    b.add_argument('--out', required=True)
    a = sub.add_parser('apply')
    a.add_argument('decisions')
    a.add_argument('--date', default=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d'))
    args = ap.parse_args(argv)
    root = Path(args.root)
    if args.cmd == 'build':
        Path(args.out).write_text(build(root), encoding='utf-8')
        print(json.dumps({'items': len(json.loads(Path(args.out).read_text(encoding='utf-8')))}))
    else:
        decisions = json.loads(Path(args.decisions).read_text(encoding='utf-8'))
        if isinstance(decisions, dict):
            decisions = list(decisions.values())
        print(json.dumps(apply(root, decisions, args.date), ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
