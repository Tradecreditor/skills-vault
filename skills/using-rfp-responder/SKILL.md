---
name: using-rfp-responder
description: Installs and runs alirezarezvani's rfp-responder skill to tag RFP requirements, map proof points to STRONG/PARTIAL/GAP and estimate win rate for a bid/no-bid call. Use when an RFP, RFQ, RFI, tender or vendor questionnaire arrives and you must decide whether to bid.
metadata:
  source_url: "https://github.com/alirezarezvani/claude-skills/tree/main/commercial/skills/rfp-responder"
  source_platform: "github"
  author: "alirezarezvani"
  captured_at: "2026-12-18T01:48:32Z"
  engagement: "repo_stars=31381"
  origin_type: "repo"
  vault_status: "reviewer-approved"
  reviewed_at: "2026-12-18T08:52:09Z"
  reviewed_by: "routine:skill-review"
  review_hash: "f51c7a2399a649fcfbfd79d3b6234bf845bb3c498fe094983261205eb4ab3358"
  review_report: "outputs/skill-reviews/2026-12-18-using-rfp-responder.md"
---

# using-rfp-responder

Install and use the upstream `rfp-responder` skill (MIT, `commercial-skills` plugin) to analyse an RFP before anyone writes the proposal.

## When to use

- An RFP / RFQ / RFI / tender or a security or vendor questionnaire has arrived and the team must decide bid, partner-bid or no-bid.
- You need every requirement tagged MANDATORY / WEIGHTED / NICE-TO-HAVE before writing an outline.
- You have a library of proof points (case studies, certifications, references) and need to see which requirements have no proof (GAP).

Not for: writing the proposal narrative, contract redlines after award, or pricing design.

## Steps

1. Install one of three ways:
   - Claude Code plugin (installs the whole commercial bundle):
     ```
     /plugin marketplace add alirezarezvani/claude-skills
     /plugin install commercial-skills@claude-code-skills
     ```
   - Skills CLI: `npx skills add alirezarezvani/claude-skills --skill rfp-responder`
   - Manual: copy `commercial/skills/rfp-responder/` from the repo into `~/.claude/skills/rfp-responder/`.
2. Before trusting a new upstream version, check the three scripts still import only the standard library and write only to stdout: `grep -nE '^\s*(import|from) |open\(|subprocess|urllib|requests' scripts/*.py`.
3. Answer the skill's seven forcing questions one at a time (STRONG/PARTIAL/GAP split on MANDATORY, incumbent, late entry, win themes, sources for every claim, pre-committed bid threshold, what the evaluators score).
4. Parse the RFP (text or markdown):
   ```bash
   python scripts/rfp_parser.py --input rfp.md --output json > parsed.json
   ```
5. Fill `assets/rfp_intake_template.md` with proof points and win themes, then build the matrix:
   ```bash
   python scripts/response_drafter.py --input draft_input.json --output markdown > matrix.md
   ```
6. Estimate win rate and get the verdict:
   ```bash
   python scripts/winrate_predictor.py --input deal_context.json --profile enterprise-software --output markdown
   ```
   Every script takes `--help` and `--sample`; run `--sample` first to see the expected input shape.
7. Take the parsed list, the matrix, the GAP audit and the verdict to the go / no-go meeting. People decide; the skill only recommends.

## Pitfalls

- Tags come from cue words (must/shall/should/may). Requirements written without those words, or in Chinese, get missed or mis-tagged; check the parsed list against the tender by hand.
- Win-rate base rates come from US B2B and federal research. Treat the number as a direction, not a forecast, in other markets.
- The skill assumes a full clause-by-clause answer with a compliance matrix. For a small-budget or vague RFQ, decide how much to commit before reusing its matrix as the proposal structure.
- On Windows set `PYTHONUTF8=1` if a script crashes printing Unicode on a legacy-codepage console (upstream README note).
- GAPs must stay GAPs: never write a proof point that has no verifiable source.

## Source

- https://github.com/alirezarezvani/claude-skills/tree/main/commercial/skills/rfp-responder (SKILL.md v2.8.0, 2026-10-30)
- Verbatim copy: `raw/20261218-rfp-responder.md`
