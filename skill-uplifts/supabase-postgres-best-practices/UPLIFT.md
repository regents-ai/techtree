# Supabase Postgres Best Practices — Techtree Skill Uplift

- **Base Skill:** [Supabase / agent-skills](https://github.com/supabase/agent-skills/tree/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices) (MIT license)
- **Full Held-Out Results:** [https://regents.sh/techtree/train/supabase-postgres-best-practices-nemotron-3-nano-4b](https://regents.sh/techtree/train/supabase-postgres-best-practices-nemotron-3-nano-4b)
- **Model Evaluated:** NVIDIA Nemotron 3 Nano 4B (`nemotron-3-nano:4b`)
- **Eval:** Postgres SQL / RLS / Schema Rule Category Diagnosis (exact prefix)
- **Eval Task & Scoring:** Given a Postgres SQL query, schema migration, RLS policy, or connection configuration, reply with the exact category Prefix (including its trailing hyphen) of the rule it breaks in Supabase Postgres Best Practices, and nothing else; an answer counts only when it matches exactly. Scored with Prime Intellect Verifiers 0.4.1.
- **Held-Out Final Test:** 37 unseen cases × 3 repeats (111 attempts per side)
- **Original Score:** **50%** (56/111)
- **Revised Score:** **91%** (101/111, `p = 1.42e-12`, **Improved**)
- **Date:** 2026-12-06

## Files

- `SKILL.md` — The winning Techtree-revised Skill evaluated on the held-out final test.
- Upstream reference/rule files and MIT attribution are preserved unchanged alongside `SKILL.md`.
