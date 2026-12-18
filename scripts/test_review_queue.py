#!/usr/bin/env python3
"""Tests for scripts/review_queue.py. Run: python3 -m unittest discover -s scripts -p 'test_*.py' -v

Each test builds a tiny vault in a temporary folder and runs the real script as a subprocess."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'review_queue.py'

PAGE = '''---
title: "A post"
slug: 20261201-a-post
type: post
status: draft
source_url: "https://example.com/a"
source_platform: web
captured_at: "2026-12-01T00:00:00Z"
tags: [topic/agent-tooling, demo]
needs_manual_text: false
---

## 摘要
摘要文字

## Key facts
- one

## 點解值得留意
because
'''
STAR = PAGE.replace('A post', 'owner/repo').replace('20261201-a-post', 'owner--repo').replace('type: post', 'type: repo').replace('2026-12-01', '2026-12-02')
SKILL = '''---
name: doing-things
description: "Does things. Use when testing."
metadata:
  origin_type: "repo"
  vault_status: "reviewer-approved"
  captured_at: "2026-12-03T00:00:00Z"
---
# Doing things
'''
INDEX = '''| slug | type | title | platform | captured | status | tags | canonical_id |
|---|---|---|---|---|---|---|---|
| 20261201-a-post | post | A post | web | 2026-12-01 | draft | topic/agent-tooling | url:1 |
| owner--repo | repo | owner/repo | web | 2026-12-02 | draft | demo | github:owner/repo |
'''
README = '''| name | vault_status | origin_type | what it does |
|---|---|---|---|
| doing-things | reviewer-approved | repo | Does things |
'''


class ReviewQueueTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        r = self.root = Path(self.tmp.name)
        for d in ('wiki/pages', 'wiki/stars', 'skills/doing-things'):
            (r / d).mkdir(parents=True)
        (r / 'wiki/pages/20261201-a-post.md').write_text(PAGE, encoding='utf-8')
        (r / 'wiki/stars/owner--repo.md').write_text(STAR, encoding='utf-8')
        (r / 'skills/doing-things/SKILL.md').write_text(SKILL, encoding='utf-8')
        (r / 'wiki/index.md').write_text(INDEX, encoding='utf-8')
        (r / 'wiki/log.md').write_text('# Log\n', encoding='utf-8')
        (r / 'skills/README.md').write_text(README, encoding='utf-8')

    def tearDown(self):
        self.tmp.cleanup()

    def run_script(self, *args):
        p = subprocess.run([sys.executable, str(SCRIPT), '--root', str(self.root), *args],
                           capture_output=True, text=True, check=True)
        return json.loads(p.stdout)

    def apply(self, decisions):
        f = self.root / 'd.json'
        f.write_text(json.dumps(decisions), encoding='utf-8')
        return self.run_script('apply', str(f), '--date', '2026-12-18')

    def test_build_lists_drafts_newest_first(self):
        out = self.root / 'items.json'
        self.assertEqual(self.run_script('build', '--out', str(out)), {'items': 3})
        items = json.loads(out.read_text(encoding='utf-8'))
        self.assertEqual([i['slug'] for i in items], ['doing-things', 'owner--repo', '20261201-a-post'])
        self.assertEqual(items[2]['summary'], '摘要文字')
        self.assertEqual(items[2]['topic'], 'agent-tooling')
        self.assertEqual(items[1]['group'], 'repo')

    def test_approve_and_reject_update_note_index_readme_and_log(self):
        res = self.apply([
            {'slug': '20261201-a-post', 'kind': 'page', 'decision': 'reject', 'note': 'not "useful"\nat all'},
            {'slug': 'owner--repo', 'kind': 'star', 'decision': 'approve'},
            {'slug': 'doing-things', 'kind': 'skill', 'decision': 'approve'}])
        self.assertEqual(res['approved'], ['owner--repo', 'doing-things'])
        self.assertEqual(res['rejected'], ['20261201-a-post'])
        page = (self.root / 'wiki/pages/20261201-a-post.md').read_text(encoding='utf-8')
        self.assertIn('\nstatus: deprecated\ndeprecated_reason: "rejected by Jeff on the review page (2026-12-18): '
                      "not 'useful' at all\"\n", page)
        self.assertIn('status: verified', (self.root / 'wiki/stars/owner--repo.md').read_text(encoding='utf-8'))
        self.assertIn('vault_status: "verified"', (self.root / 'skills/doing-things/SKILL.md').read_text(encoding='utf-8'))
        index = (self.root / 'wiki/index.md').read_text(encoding='utf-8')
        self.assertIn('| 2026-12-01 | deprecated |', index)
        self.assertIn('| 2026-12-02 | verified |', index)
        self.assertIn('| doing-things | verified |', (self.root / 'skills/README.md').read_text(encoding='utf-8'))
        log = (self.root / 'wiki/log.md').read_text(encoding='utf-8')
        self.assertIn('## [2026-12-18] deprecate | A post | 20261201-a-post\n', log)
        self.assertIn('## [2026-12-18] review | doing-things verified by Jeff | skills/doing-things\n', log)

    def test_rejected_skill_gets_reason_under_metadata(self):
        self.apply([{'slug': 'doing-things', 'kind': 'skill', 'decision': 'reject'}])
        text = (self.root / 'skills/doing-things/SKILL.md').read_text(encoding='utf-8')
        self.assertIn('  vault_status: "deprecated"\n  deprecated_reason: "rejected by Jeff on the review page (2026-12-18)"\n', text)

    def test_second_run_skips_and_bad_entries_are_refused(self):
        self.apply([{'slug': 'owner--repo', 'kind': 'star', 'decision': 'approve'}])
        res = self.apply([
            {'slug': 'owner--repo', 'kind': 'star', 'decision': 'approve'},
            {'slug': '../etc/passwd', 'kind': 'page', 'decision': 'reject'},
            {'slug': 'missing', 'kind': 'page', 'decision': 'reject'}])
        self.assertEqual(res['approved'], [])
        self.assertEqual([s['why'] for s in res['skipped']], ['not draft', 'bad entry', 'no such note'])
        log = (self.root / 'wiki/log.md').read_text(encoding='utf-8')
        self.assertEqual(log.count('owner/repo verified by Jeff'), 1)


if __name__ == '__main__':
    unittest.main()
