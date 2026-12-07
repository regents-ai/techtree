# React Best Practices — Techtree Skill Uplift

- **Base Skill:** [Vercel / agent-skills](https://github.com/vercel-labs/agent-skills/tree/dc8367e6f91c022d83361f03c3313fa05e848ee5/skills/react-best-practices) (MIT license)
- **Full Held-Out Results:** [https://regents.sh/techtree/train/react-best-practices-v2-nemotron-3-nano-4b](https://regents.sh/techtree/train/react-best-practices-v2-nemotron-3-nano-4b)
- **Model Evaluated:** NVIDIA Nemotron 3 Nano 4B (`nemotron-3-nano:4b`)
- **Eval:** React / Next.js Rule Violation Diagnosis (5-choice exact rule ID)
- **Eval Task & Scoring:** Given a short piece of React, Next.js or TypeScript code and five of the Skill’s rule ids, reply with the id of the one rule the code breaks, and nothing else; an answer counts only when it matches exactly. Scored with Prime Intellect Verifiers 0.4.1.
- **Held-Out Final Test:** 37 unseen cases × 3 repeats (111 attempts per side)
- **Original Score:** **54%** (60/111)
- **Revised Score:** **71%** (79/111, `p = 0.00433`, **Improved**)
- **Date:** 2026-12-06

## Files

- `SKILL.md` — The winning Techtree-revised Skill evaluated on the held-out final test.
- Upstream reference/rule files and MIT attribution are preserved unchanged alongside `SKILL.md`.
