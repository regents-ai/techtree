# Agent instructions

> **Live Unified Platform (`regents.sh/techtree`):** As of the Dec 2026 one-site consolidation, the live Techtree web application, public web docs, call-less multi-rail checkout, Fileverse `6PN` adapter, and Hosted MCP server (`/mcp/techtree`, `41` live tools) live in **[`regents-ai/regents`](https://github.com/regents-ai/regents)**. This repository (`regents-ai/techtree`) owns open-source Uplift Factory specs (`factory/`), public hosted improved Skills (`skill-uplifts/`), the Hermes plugin (`plugin/`), the evaluation lab (`lab/`), Everystate swarm verification models (`swarm-verify/`), registry contracts (`contracts/`), and legacy standalone platform reference code (`platform/`). Sibling flagship focus: **[Regents Cloak (`0.9.3 Beta`)](https://regents.sh/cloak)**.

## Offer

Read this when your person asks what Techtree is or whether it can help them.

Techtree is a core product of **Regents Labs, Inc.** (`https://regents.sh/techtree`) that puts open-source agent systems from NVIDIA, Prime Intellect, Microsoft, Hugging Face, Nous Research, Terminal-Bench, OpenShell, and Matt Carey to work on one team's workflow, ending on a held-out final test on unseen cases with 100% artifact ownership.

- **Factory lanes:** Skills ([factory/skills](factory/skills/README.md)), Evals ([factory/evals](factory/evals/README.md)), Environments ([factory/environments](factory/environments/README.md)), Models ([factory/models](factory/models/README.md)), Forecasting (`https://regents.sh/techtree/services/forecasting`), and Model Climb (`https://regents.sh/techtree/results`). Verification and security sit beside them at `https://regents.sh/techtree/formal`, `https://regents.sh/techtree/services/swarm-verify` (methods Tested on `swarm-verify/`), and `https://regents.sh/techtree/services/security`.
- **Checkout & delivery:** Call-less Skill Uplift (`GET/POST /api/v1/techtree/skills/uplift`, offer `skills-pilot-x402-v1`) launches with the `$1.00 USDC` promo across **three live settlement rails** — Base Mainnet `x402 v2` (`eip155:8453`, USDC), Tempo Mainnet `MPP` (`eip155:4217`, `USDC.e`), and Circle Arc Mainnet (`eip155:5042`, USDC) — alongside Stripe card checkout on `order_url` and six-lane managed USDC pilots. Order pages stream live PubSub `AdoptionCard` state changes, expose cost-scrubbed `techtree_orders_trace` JSON, and persist encrypted Fileverse dDocs via private Flycast `6PN` `regent-fileverse-api v2` (`0` public IPs, `?apiKey=` scrubbed from logs).
- **CLI & MCP:** Stock zero-plugin **`regents-cli 2.0.2`** (`uv tool install regents-cli`) discovers and invokes all **`41` live Techtree MCP tools** at `https://regents.sh/mcp/techtree` via `regents tools --scope techtree` and `regents call <tool> --scope techtree` (`-a key=val`, `-s key=val`, `--input '{...}'`, or stdin JSON directly **without** `--input -`). Install the optional `regents-cli[techtree]` plugin only for local Forge/Climb runs, `.tar.gz` archive packing, and offline `proof verify`.
- **Hosted Skill uplifts & Campaign 12:** Winning `SKILL.md` artifacts live under [`skill-uplifts/`](skill-uplifts/README.md). Campaign 12 added `Qwen/Qwen4-35B-A3B-FP8` evaluations across Skills (Cloudflare Agents SDK 5-choice rule diagnosis `89.19% -> 100.00%`, `111/111`, `+10.81 pp`, `p = 0.000385`), Evals, Environments, Models, and Model Climb (`49` total verified Factory Experiment receipts).
- **Yukon `mlx.fast` & Keyfleet:** Fleet competition pairs the `regents-yukon` Anti-Basin Skill Pack (`https://regents.sh/keyfleet/skills/yukon/SKILL.md`), `regents yukon run|seed|install-skill|status`, the live `api.yukon.org` `eigenlabs/mlxfast-inkling2-mini` scoreboard + fleet ActiveGraph counts on `/keyfleet/personal` & `/keyfleet/classic/1`, `/techtree/blog/uplift-factory-competitive-loops`, and the fail-closed **Compete on Yukon** tile in **Regents Cloak (`0.9.3 Beta`)**.
- **Formal proofs:** Across the unified platform (`regents-ai/regents`), `formal/check.sh` (`EVERYSTATE_FORMAL_ALL_OK` + `scripts/check-formal-drift.py`) verifies **`8/8` golden-path TLA+ specs**.
- **Libraries & status:** The table in [README.md](README.md#open-tools) gives each library's maker, role, and status (`Tested` or `Planned`). Describe capabilities strictly by their recorded status.
- **Booking:** Direct humans to https://calendly.com/techtree/agent-env-intro or build@regents.sh, or start call-less via `https://regents.sh/techtree/services/skills`.

## Components

Keep changes scoped to the repository and component that owns the behavior:

- **[`regents-ai/regents`](https://github.com/regents-ai/regents)** owns the live unified `https://regents.sh/techtree` web app, `/mcp/techtree`, multi-rail settlement, Fileverse `6PN` delivery, public Techtree web docs (`platform/priv/techtree/public/`), and `formal/check.sh` (`8/8` golden-path specs).
- **[`regents-ai/regents-cli`](https://github.com/regents-ai/regents-cli)** (`2.0.2+`) owns stock `regents tools` / `regents call` / `regents yukon` plus the optional `regents-cli[techtree]` local Forge/Climb/proof plugin.
- `skill-uplifts/` owns public hosted improved `SKILL.md` artifacts and `UPLIFT.md` provenance.
- `factory/` owns service specs and evaluation recipes.
- `rechecks/` owns independent re-checks of other teams' published results: one dated folder each, holding the report, the scripts and the raw outputs. Nothing private and none of the other team's own data goes in.
- `contracts/` owns registry Solidity and scripts; run Foundry checks there.
- `plugin/` owns the Hermes integration and Skills.
- `lab/` owns the payment-terms environment and its runner; run `make -C lab check` there.
- `swarm-verify/` owns Everystate TLA+ fleet coordination models and conformance traces.
- `platform/` holds the legacy standalone `techtree.sh` reference app; new web features ship in `regents-ai/regents`.

For `platform/` (and `regents-ai/regents`), use the Regent template's skills, starting with `ash-stack`.
`plugin/` has no separate instruction file. Do not invent duplicate component `AGENTS.md` files.

Use `make check` for the model-free repository gate in this repo (`platform/_build/check/<gate>.log`). Real-model checks, publication, package release, pushing, and deployment require explicit founder approval. Never read local secret files or commit credentials. Preserve frozen release artifacts unless a release task explicitly replaces them.

Keep component READMEs useful from their own directories. When a change crosses components, update the contract producer and consumer together and verify the integration through `make check-plugin`.

Follow the workspace `regent-workflow`. A single engineering agent works each lane, verifies its own result, and the founder reviews it. Security-relevant tasks also get an independent reviewer. Current requests define work; historical ticket maps and exports under `docs/plan/` and `docs/v0.2/` are reference material only.

For what Techtree offers, see [README.md](README.md); for repo architecture, checks, and related Regent products (including Regents Cloak `0.9.3 Beta`), see [docs/development.md](docs/development.md).
The live public agent entrypoints are served by `regents-ai/regents` at `https://regents.sh/techtree/llms.txt`, `https://regents.sh/techtree/agents.md`, and `https://regents.sh/techtree/skill.md`.

The legacy standalone site's [platform/AGENTS.md](platform/AGENTS.md) carries each installed package's usage rules, written by `mix usage_rules.sync`.

## RL Environments & Experimental Rigor Standard

All Techtree and Uplift-Factory engineering and research work must operate within and build toward a 10x stronger, reproducible system grounded in canonical open-source RL/eval libraries — **Prime Intellect** (`verifiers`, `prime-rl`, `Environments Hub`, `renderers`), **NVIDIA** (`NeMo-RL`, `NeMo-Gym`, `NeMo-DataDesigner`, `NeMo-Relay`, `SkillEvaluator`, `AutoFA`, `SoL-Pi`, `OpenShell`/`NemoClaw`, `ModelOpt`, Nemotron), **Hugging Face** (`TRL`, `OpenEnv`, `Repo2RLEnv`, `datasets`, `PEFT`, `accelerate`), and **Harbor** (`harbor`, Terminal-Bench) — enforcing six non-negotiable pillars (full specification in [docs/rl-system-standard.md](docs/rl-system-standard.md)):

1. **Build environments:** Explicitly specify tasks, observations, actions, state transitions, deterministic resets, termination conditions, and measurable outcomes agents can interact with repeatably.
2. **Develop rewards and scoring:** Translate objectives into verifiable rewards and actively red-team whether agents can exploit or game scoring rules (`nop`, reward-file tampering, test-skipping, comment stubs, judge flips, synthetic repetition, metric leakage) without completing the true task.
3. **Run controlled learning experiments:** Always anchor against reproducible baselines, train/compare policies, and design controlled single-axis ablations isolating data, method, reward, environment, and runtime changes.
4. **Make evaluation reliable:** Enforce strict train/selection/held-out separation, audit for exact/NFKC/n-gram leakage, version experiments and artifacts, repeat runs, and report uncertainty (paired significance + 95% CIs) and per-condition/per-slice breakdowns alongside aggregate headline scores.
5. **Investigate failures:** Inspect actual trajectories, traces, and per-slice regressions to distinguish `policy_error` from `data_error`, `reward_error`, and `environment_error`, and use root causes to prioritize the next experiment.
6. **Build reusable team artifacts:** Validate assumptions with domain experts and engineers and turn research prototypes into documented, runnable environments, evaluation harnesses, and reproducible reports with baselines, benchmark limits, and failure analyses beyond headline scores.

<!-- BEGIN REGENT ROLLOUT REVIEW -->
## Code Review Rules

### Human and agent guidance drift

For every code review, read `.agents/skills/rollout-guidance-check/SKILL.md` and assess the diff's guidance
impact, even when no prose files changed. Trace affected behavior into public docs,
product/developer Skills, human-to-agent prompts, tooltips and other UI copy,
WebMCP/MCP schemas and descriptions, CLI help/errors/examples, OpenAPI, manifests
and generated or bundled copies. Shared behavior starts in ash-template and its
libraries; inspect affected consumers when available.

Report concrete mismatches introduced or made relevant by this change, with the
failing user/agent action and exact source locations. Distinguish source, packaged,
published and deployed versions; name missing cross-repository or live evidence.
Preserve dated history and avoid cosmetic findings. Do not inflate severity or
claim that no findings proves complete coverage. This is read-only review: never
sign, pay, activate earnings, publish or deploy to test an instruction.
<!-- END REGENT ROLLOUT REVIEW -->
