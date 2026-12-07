# Gitmoji — Techtree Skill Uplift

- **Base Skill:** [GitHub / awesome-copilot](https://github.com/github/awesome-copilot/tree/541d8f04995bdd454bbaea0c215c2a8ef7f21935/skills/gitmoji) (MIT license)
- **Full Held-Out Results:** [https://regents.sh/techtree/train/gitmoji-nemotron-3-nano-4b](https://regents.sh/techtree/train/gitmoji-nemotron-3-nano-4b)
- **Model Evaluated:** NVIDIA Nemotron 3 Nano 4B (`nemotron-3-nano:4b`)
- **Eval:** Commit Intent to Gitmoji Shortcode Classification (exact shortcode)
- **Eval Task & Scoring:** Given a plain description of one change, reply with the gitmoji shortcode the commit should use, such as :bug:, and nothing else; an answer counts only when it matches exactly. Scored with Prime Intellect Verifiers 0.4.1.
- **Held-Out Final Test:** 39 unseen cases × 3 repeats (117 attempts per side)
- **Original Score:** **68%** (79/117)
- **Revised Score:** **85%** (99/117, `p = 0.00136`, **Improved**)
- **Date:** 2026-11-14

## Files

- `SKILL.md` — The winning Techtree-revised Skill evaluated on the held-out final test.
- Upstream reference/rule files and MIT attribution are preserved unchanged alongside `SKILL.md`.
