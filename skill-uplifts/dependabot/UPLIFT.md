# Dependabot — Techtree Skill Uplift

- **Base Skill:** [GitHub / awesome-copilot](https://github.com/github/awesome-copilot/tree/9fd4597c60d7ca3c290fe8d142797e96f1d306f8/skills/dependabot) (MIT license)
- **Full Held-Out Results:** [https://regents.sh/techtree/train/dependabot-nemotron-3-nano-4b](https://regents.sh/techtree/train/dependabot-nemotron-3-nano-4b)
- **Model Evaluated:** NVIDIA Nemotron 3 Nano 4B (`nemotron-3-nano:4b`)
- **Eval:** Repository Ecosystem Detection (exact sorted comma-separated list)
- **Eval Task & Scoring:** Given a repository’s file list, reply with the Dependabot package ecosystems it needs, as an alphabetical, comma-separated list and nothing else; an answer counts only when it matches exactly. Scored with Prime Intellect Verifiers 0.4.1.
- **Held-Out Final Test:** 38 unseen cases × 3 repeats (114 attempts per side)
- **Original Score:** **35%** (40/114)
- **Revised Score:** **81%** (92/114, `p = 2.86e-13`, **Improved**)
- **Date:** 2026-11-14

## Files

- `SKILL.md` — The winning Techtree-revised Skill evaluated on the held-out final test.
- Upstream reference/rule files and MIT attribution are preserved unchanged alongside `SKILL.md`.
