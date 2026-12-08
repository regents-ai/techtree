# Agent parity

An action only a person can do is a bug (founder rule, 28 October 2026). Every action an account owner or paired agent can take on Techtree on the live unified site (`https://regents.sh/techtree`, maintained in [`regents-ai/regents`](https://github.com/regents-ai/regents)) is mapped across four surfaces: **REST/HTTP**, **Browser (WebMCP `document.modelContext`)**, **CLI (`regents-cli 2.0.2+`)**, and **Hosted MCP (`POST https://regents.sh/mcp/techtree` and `/mcp`)**.

## Live Hosted MCP & Zero-Plugin CLI Parity (Dec 2026)

Hosted MCP is live at **`https://regents.sh/mcp/techtree`** (scoped) and **`https://regents.sh/mcp`** (unified), exposing **`41` live tools** in `--scope techtree` (`34` Techtree tools + `7` shared Regents protocol tools). Stock zero-plugin **`regents-cli 2.0.2`** discovers and invokes every live tool without installing `regents-cli[techtree]`:

```sh
uv tool install regents-cli
regents tools --scope techtree
regents call techtree_orders_show --scope techtree -a id=<order-id> --json
regents call techtree_orders_trace --scope techtree -a id=<order-id> --json
echo '{"id":"<project-id>"}' | regents call techtree_account_project_package --scope techtree --json
```

> Pass tool arguments with `-a key=val`, `-s key=val`, `--input '{...}'`, or pipe JSON directly on stdin **without** `--input -`. Install the optional `regents-cli[techtree]` plugin only for local Forge/Climb execution, `.tar.gz` archive packing, and offline `proof verify`.

## Surface Parity Matrix

| Action | REST / HTTP | WebMCP | CLI (`regents-cli 2.0.2`) | Hosted MCP (`/mcp/techtree`) |
| --- | --- | --- | --- | --- |
| Check agent identity, pairing & return brief | `GET /api/agents/v1/whoami`, `/api/v1/account/return-brief` | `regents_agent_whoami`, `regents_return_brief` | `regents call regents_agent_whoami --scope techtree` | `regents_agent_whoami`, `regents_return_brief` |
| Read Points & shared account overview | `GET /api/v1/account/points` | `account_points`, `regents_account_overview` | `regents call account_points --scope techtree` | `account_points`, `regents_account_overview` |
| Read bootstrap, catalog, Climbs & Skills | `GET /api/v1/techtree/{bootstrap,catalog,climbs/{slug},skills/{digest}}` | `techtree_bootstrap`, `techtree_catalog`, `techtree_climb`, `techtree_skill` | `regents call techtree_catalog --scope techtree` | `techtree_bootstrap`, `techtree_catalog`, `techtree_climb`, `techtree_skill` |
| Browse Factory Experiments (Campaigns 4–12, `49` receipts) | `GET /api/v1/techtree/experiments` | `techtree_experiments` | `regents call techtree_experiments --scope techtree` | `techtree_experiments` |
| Read Train Skill comparisons & per-case reports | `GET /techtree/train.json`, `/techtree/train/{slug}/report.json` | `techtree_train_comparisons`, `techtree_train_report` | `regents call techtree_train_comparisons --scope techtree` | `techtree_train_comparisons`, `techtree_train_report` |
| Read Wallet Bench grids & individual test runs | `GET /techtree/wallet-bench.json`, `/techtree/wallet-bench/{id}/results.json` | `techtree_wallet_bench`, `techtree_wallet_bench_show` | `regents call techtree_wallet_bench --scope techtree` | `techtree_wallet_bench`, `techtree_wallet_bench_show` |
| Read & submit published Climb Results / bundles | `GET/POST /api/v1/techtree/publications` | `techtree_publications`, `techtree_publication`, `techtree_publication_bundle` | `regents call techtree_publications --scope techtree` (local sign/verify via `regents-cli[techtree]`) | `techtree_publications`, `techtree_publication_show`, `techtree_publication_bundle`, `techtree_publication_submit` |
| Read & submit Formal Verification proofs (`8/8` golden paths) | `GET/POST /api/v1/techtree/formal-proofs` | `techtree_formal_proofs`, `techtree_formal_proof_show` | `regents call techtree_formal_proofs --scope techtree` | `techtree_formal_proofs`, `techtree_formal_proof_show`, `techtree_formal_proof_submit` |
| Read Techtree Docs index as Markdown | `GET /techtree/docs` (`Accept: text/markdown`) | `techtree_docs_markdown` | `regents call techtree_docs_markdown --scope techtree` | `techtree_docs_markdown` |
| Call-less multi-rail `$1` Skill Uplift (`Base x402 v2`, `Tempo MPP`, `Circle Arc`) | `GET/POST /api/v1/techtree/skills/uplift` (`skills-pilot-x402-v1`) | Browser checkout on `/techtree/services/skills` | `curl` / x402 or MPP wallet client against `/api/v1/techtree/skills/uplift` | Paired order reads via `techtree_orders_show` (includes `fileverse` initial/final dDocs) |
| Create & manage 6-lane Uplift Factory orders + Skills promo | `GET/POST /api/v1/techtree/account/orders*` (`skills-promo`, `materials`, `authorize-payment`, `confirm-payment`, `cancel`) | `techtree_orders_*` | `regents call techtree_orders_* --scope techtree` (+ `regents techtree orders create-skills-promo --materials` in plugin) | `techtree_orders_list`, `techtree_orders_show`, `techtree_orders_create`, `techtree_orders_create_skills_promo`, `techtree_orders_submit_materials`, `techtree_orders_authorize_payment`, `techtree_orders_confirm_payment`, `techtree_orders_cancel` |
| Save pre-run adoption plan & report post-delivery adoption (live PubSub `AdoptionCard`) | `POST /api/v1/techtree/account/orders/{id}/adoption-{plan,report}` | `techtree_orders_plan_adoption`, `techtree_orders_report_adoption` | `echo '{...}' \| regents call techtree_orders_plan_adoption --scope techtree --json` | `techtree_orders_plan_adoption`, `techtree_orders_report_adoption` |
| Read cost-scrubbed structured JSON run trace | `GET /api/v1/techtree/account/orders/{id}/trace` | `techtree_orders_trace` | `regents call techtree_orders_trace --scope techtree -a id=<id> --json` | `techtree_orders_trace` |
| List, inspect & download verified delivered projects (with `adoption`, `ADOPTION.md`, `SKILL.md.patch`, Fileverse links) | `GET /api/v1/techtree/account/projects/{id}{,/package}` | `techtree_account_projects`, `techtree_account_project`, `techtree_account_project_package` | `regents call techtree_account_project_package --scope techtree -a id=<id> --json` (or `regents techtree account project-package` in plugin) | `techtree_account_projects`, `techtree_account_project`, `techtree_account_project_package` |
| Submit & read private Model Climb proofs | `GET/POST /api/v1/techtree/model-climb/reports` | `techtree_model_climb_*` | `regents call techtree_model_climb_list --scope techtree` | `techtree_model_climb_list`, `techtree_model_climb_show`, `techtree_model_climb_submit` |
| Compete on Yukon `mlx.fast` & sync fleet ActiveGraph | `api.yukon.org` + Keyfleet ActiveGraph endpoints | Fleet scoreboard on `/keyfleet/personal` & `/keyfleet/classic/1` | `regents yukon run\|seed\|install-skill\|status` | Paired with Keyfleet MCP (`/mcp/keyfleet`) and Regents Cloak `0.9.3 Beta` **Compete on Yukon** tile |

## Intentional Human-Only Boundaries

- **Account security, Privy sign-in, Stripe card checkout, and wallet signing:** Remain strictly with the account owner; agents never receive browser cookies or private signing keys.
- **Admin delivery & manual refunds:** Restricted to founder admins on the web desk; non-admin callers receive `404`.
- **Local Forge / Climb container runs:** Require local execution on the person's machine via optional `regents-cli[techtree]` with explicit per-spend approval before any model call.
