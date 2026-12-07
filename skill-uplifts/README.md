# Techtree Skill Uplifts

Hosted, reproducible improved versions of public MIT-licensed agent Skills evaluated by [Techtree](https://regents.sh/techtree) on held-out exact-match test suites.

Each subfolder contains the exact winning `SKILL.md` that achieved the published held-out result (alongside unchanged upstream reference files and `UPLIFT.md` provenance).

| Improved Skill | Base Skill | Model Evaluated | Eval | Original | Revised | Full Report |
| --- | --- | --- | --- | --- | --- | --- |
| [React Best Practices](./react-best-practices/) | [Base Skill](https://github.com/vercel-labs/agent-skills/tree/dc8367e6f91c022d83361f03c3313fa05e848ee5/skills/react-best-practices) | `nemotron-3-nano:4b` | React / Next.js Rule Violation Diagnosis (5-choice exact rule ID) | 54% (60/111) | **71%** (79/111) | [Results](https://regents.sh/techtree/train/react-best-practices-v2-nemotron-3-nano-4b) |
| [Supabase Postgres Best Practices](./supabase-postgres-best-practices/) | [Base Skill](https://github.com/supabase/agent-skills/tree/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices) | `nemotron-3-nano:4b` | Postgres SQL / RLS / Schema Rule Category Diagnosis (exact prefix) | 50% (56/111) | **91%** (101/111) | [Results](https://regents.sh/techtree/train/supabase-postgres-best-practices-nemotron-3-nano-4b) |
| [React Composition Patterns](./vercel-composition-patterns/) | [Base Skill](https://github.com/vercel-labs/agent-skills/tree/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/composition-patterns) | `nemotron-3-nano:4b` | React Component Composition Rule Diagnosis (exact rule ID) | 65% (72/111) | **95%** (106/111) | [Results](https://regents.sh/techtree/train/vercel-composition-patterns-nemotron-3-nano-4b) |
| [Dependabot](./dependabot/) | [Base Skill](https://github.com/github/awesome-copilot/tree/9fd4597c60d7ca3c290fe8d142797e96f1d306f8/skills/dependabot) | `nemotron-3-nano:4b` | Repository Ecosystem Detection (exact sorted comma-separated list) | 35% (40/114) | **81%** (92/114) | [Results](https://regents.sh/techtree/train/dependabot-nemotron-3-nano-4b) |
| [Gitmoji](./gitmoji/) | [Base Skill](https://github.com/github/awesome-copilot/tree/541d8f04995bdd454bbaea0c215c2a8ef7f21935/skills/gitmoji) | `nemotron-3-nano:4b` | Commit Intent to Gitmoji Shortcode Classification (exact shortcode) | 68% (79/117) | **85%** (99/117) | [Results](https://regents.sh/techtree/train/gitmoji-nemotron-3-nano-4b) |
