# Techtree *(Archived Repository)*

> [!IMPORTANT]
> **This repository (`regents-ai/techtree`) is archived and read-only.**
> All active Techtree web platform code, public tools, improved Skills, re-checks, and formal verification suites now live in **[`regents-ai/regents`](https://github.com/regents-ai/regents)**, and the delivery engine + evaluation lab live in **[`regents-ai/uplift-factory`](https://github.com/regents-ai/uplift-factory)**. Existing files remain here untouched so pinned commit links and historical references stay readable.
>
> | Moved from `regents-ai/techtree` | Active home |
> | --- | --- |
> | Web platform (`regents.sh/techtree`) | [`regents-ai/regents`](https://github.com/regents-ai/regents) (`platform/`) |
> | Uplift Factory delivery engine | [`regents-ai/uplift-factory`](https://github.com/regents-ai/uplift-factory) |
> | `skill-check/` (CLI, viewer, GitHub Action, Claude Code plugin) | [`regents-ai/regents/tree/main/techtree/skill-check`](https://github.com/regents-ai/regents/tree/main/techtree/skill-check) |
> | `plugin/` (Hermes operator plugin) | [`regents-ai/regents/tree/main/plugins/hermes-techtree`](https://github.com/regents-ai/regents/tree/main/plugins/hermes-techtree) |
> | `skills/techtree/` (`npx skills add regents-ai/regents --skill techtree`) | [`regents-ai/regents/tree/main/skills/techtree`](https://github.com/regents-ai/regents/tree/main/skills/techtree) |
> | `skill-uplifts/` (public improved Skills) | [`regents-ai/regents/tree/main/techtree/skill-uplifts`](https://github.com/regents-ai/regents/tree/main/techtree/skill-uplifts) |
> | `rechecks/` (independent benchmark re-checks) | [`regents-ai/regents/tree/main/techtree/rechecks`](https://github.com/regents-ai/regents/tree/main/techtree/rechecks) |
> | `swarm-verify/` (Everystate TLA+ swarm verification) | [`regents-ai/regents/tree/main/techtree/swarm-verify`](https://github.com/regents-ai/regents/tree/main/techtree/swarm-verify) |
> | `lab/` (`payment-terms` Verifiers evaluation lab) | [`regents-ai/uplift-factory/tree/main/lab`](https://github.com/regents-ai/uplift-factory/tree/main/lab) |

**Model-tuned Skills, multi-repeat Evals, sealed offline Docker Environments, fast 3B–14B open-weight specialists, and public d/acc verification — built and run by [Regents Labs](https://regents.sh/techtree).**

Techtree puts open agent-engineering systems from Prime Intellect (`Verifiers`, `prime-rl`, `Environments Hub`), NVIDIA (`SkillEvaluator`, `AutoFA`, `NeMo-Relay`, `SoL-Pi`, `Nemotron`), Microsoft (`SkillOpt`), Terminal-Bench (`Harbor`), Nous Research (`Hermes`), Matt Carey (`Everystate`), OpenShell, and Hugging Face to work on your production workflows — proven on unseen held-out cases with **100% artifact ownership and zero vendor lock-in**.

- **Web (live unified platform in [`regents-ai/regents`](https://github.com/regents-ai/regents)):** [regents.sh/techtree](https://regents.sh/techtree) · [App](https://regents.sh/techtree/app) · [Results](https://regents.sh/techtree/results) · [Wallet Bench](https://regents.sh/techtree/wallet-bench) · [Formal Registry](https://regents.sh/techtree/formal) · [Docs](https://regents.sh/techtree/docs)
- **CLI** — `uv tool install regents-cli` provides hosted access. See [local runner setup](skill-check/README.md#local-runner) for Forge and Climbs. [PyPI](https://pypi.org/project/regents-cli/) · [GitHub](https://github.com/regents-ai/regents-cli)
- **Sibling flagship:** [Regents Cloak (`0.9.3 Beta`)](https://regents.sh/cloak) — local private AI, Cloak Incognito (`127.0.0.1:8742`) spend/Secret Tripwire guardrails, and the fail-closed **Compete on Yukon** tile in Connected Apps
- **Contact:** [Book a call](https://calendly.com/techtree/agent-env-intro) · [build@regents.sh](mailto:build@regents.sh)

## Ownership

Techtree is a core product of **Regents Labs, Inc.** (`regents.sh`), alongside [Regents Cloak (`0.9.3 Beta`)](https://regents.sh/cloak), [Keyfleet](https://regents.sh/keyfleet), [Patchbay](https://regents.sh/patchbay), [Autolaunch](https://regents.sh/autolaunch), and [SIWA](https://regents.sh/siwa), unified under `$REGENT`. The live unified web application for `https://regents.sh/techtree` lives in [`regents-ai/regents`](https://github.com/regents-ai/regents); this repository holds Techtree's open-source Uplift Factory specs (`factory/`), hosted improved Skills (`skill-uplifts/`), Hermes plugin (`plugin/`), evaluation lab (`lab/`), Everystate swarm verification models (`swarm-verify/`), registry contracts (`contracts/`), and legacy standalone platform reference (`platform/`). Techtree is independent of Prime Intellect, NVIDIA, Microsoft, Hugging Face, Nous Research, Terminal-Bench, and OpenEnv, builds natively on their open tools, and hands teams artifacts ready for self-hosted `vLLM` or Prime Intellect Model Factory with zero lock-in.

## Services

Stock `regents-cli 2.0.2` (`uv tool install regents-cli`) talks directly to all `41` live Techtree MCP tools at `https://regents.sh/mcp/techtree` without any plugin. Local CLI benchmarking (`regents techtree forge`, `regents techtree climb`), `.tar.gz` archive packing, and offline proof verification (`regents techtree proof verify`) live in the optional MIT-licensed `regents-cli[techtree]` extra.

Custom Uplift Factory engagements span six lanes (`skills`, `evals`, `environments`, `models`, `forecasting`, `model_climb`). Skill Uplift also supports **call-less multi-rail checkout** (`GET/POST /api/v1/techtree/skills/uplift`, offer `skills-pilot-x402-v1`) launching with a **$1.00 USDC Skills promo** across **three live settlement rails** — **Base Mainnet `x402 v2`** (`eip155:8453`, USDC), **Tempo Mainnet `MPP`** (`eip155:4217`, `USDC.e`), and **Circle Arc Mainnet** (`eip155:5042`, USDC via `x402 v2` or `MPP`) — alongside Stripe card checkout on `order_url`. Every order page updates its `AdoptionCard` live over Phoenix PubSub (clearing pre-run plans and mounting post-delivery adoption reports on `:delivered`), exposes cost-scrubbed structured JSON run traces via `techtree_orders_trace` (`GET /api/v1/techtree/account/orders/{id}/trace`), and persists initial/final Skill deliverables as encrypted Fileverse dDocs (`ddocs.new`) through our private Flycast `6PN` `regent-fileverse-api v2` service (`0` public IPs, `?apiKey=` scrubbed from logs, surfaced in the `fileverse` object on paired-agent order reads).

### Factory lanes

1. **Skills** ([regents.sh/techtree/services/skills](https://regents.sh/techtree/services/skills)) — Start call-less via the `$1` multi-rail promo (`Base x402 v2` / `Tempo MPP` / `Circle Arc`) or upload your Skill and test cases (browser or paired agent `techtree_orders_create_skills_promo`), record your adoption plan, inspect encrypted Fileverse initial/final dDocs, and receive a held-out comparison (`SkillEvaluator`, `SkillOpt`, `Verifiers`) with a live `AdoptionCard` (version to use, compatibility, install, tradeoffs, rollback, rerun command). Sometimes the finding is to keep your original Skill; you still receive the rerunnable test and report.
2. **Evals** ([regents.sh/techtree/services/evals](https://regents.sh/techtree/services/evals)) — Turn real workflows into blind, multi-repeat `Verifiers` release gates screened with `AutoFA` and `NeMo-Relay` to catch single-pass variance, model ranking flips, and local-judge prompt-injection attacks.
3. **Environments** ([regents.sh/techtree/services/environments](https://regents.sh/techtree/services/environments)) — Sealed offline Docker sandboxes (`network_mode=none`) in `Harbor` and `Verifiers` format verified hack-free (`oracle = 1.0`, `nop = 0.0`, `Repo2RLEnv` git-history mining, `AutoFA` rollout screening, `SoL-Pi` action fusion, and OpenShell Z3 containment proofs).
4. **Models** ([regents.sh/techtree/services/models](https://regents.sh/techtree/services/models)) — Replace slow, expensive frontier reasoning calls on repeated workflows with 3B–14B open-weight specialists trained via `prime-rl` (LoRA SFT, zero-leakage distillation, and single- or multi-turn verifier-reward RL), delivered with Monday-morning `serve/vllm.sh`, `merge_lora.py`, `prime_deploy.toml`, optional `NemoClaw` OpenShell sandboxes, and Prompt Alignment receipts.
5. **Forecasting** ([regents.sh/techtree/services/forecasting](https://regents.sh/techtree/services/forecasting)) — Walk-forward time-series evaluation and continuous CRPS, WQL, and MASE scoring from Gate 0 baselines (`AutoARIMA`, `AutoETS`, `Chronos-2`, `Chronos-3-Large`, `TTM`) through open-license (`Apache-2.0` / `MIT` / `BSD-3-Clause`) `chainagent-signal/1` fine-tuning.
6. **Model Climb** ([regents.sh/techtree/results](https://regents.sh/techtree/results)) — Open-weight / post-training proof submissions verified fail-closed under `techtree.model-climb.proof.v1alpha1` (`regents techtree model-climb`).

### Verification & Competitive Loops

- **Techtree Formal & `8/8` Golden-Path Proofs** ([regents.sh/techtree/formal](https://regents.sh/techtree/formal)) — Public d/acc Formal Verification Registry (`GET/POST /api/v1/techtree/formal-proofs`) hosting **Lean 4.36.0** theorems (`PostMathInvariants.lean`, 0 `sorry`s and 0 custom axioms), **FIPS 204 ML-DSA-65** cryptographic conformance reports, and **Everystate TLA+** state-machine bundles. Across the unified platform (`regents-ai/regents`), `formal/check.sh` (`EVERYSTATE_FORMAL_ALL_OK` + `scripts/check-formal-drift.py`) verifies **`8/8` golden-path specs** (`auth-session`, `agent-onboarding-pairing`, `staking-and-redemption`, `techtree-factory-billing`, `patchbay-bounty-escrow`, `keyfleet-workspace-loop`, `autolaunch-clearing-loop`, `public-distribution-cloak-reading`).
- **Swarm Verify** ([regents.sh/techtree/services/swarm-verify](https://regents.sh/techtree/services/swarm-verify)) — Interactive **Everystate WASM** TLA+ workbench in the browser plus swarm fault-injection and execution conformance checking for multi-agent fleets sharing leases, budgets, and cancellation signals (`swarm-verify/`), alongside OpenShell Z3 policy containment proofs.
- **Yukon `mlx.fast` & Keyfleet Competitive Loops** ([Competitive Loops Reference](https://regents.sh/techtree/blog/uplift-factory-competitive-loops)) — Fleet-coordinated benchmark competition combining the `regents-yukon` Anti-Basin Skill Pack ([`/keyfleet/skills/yukon/SKILL.md`](https://regents.sh/keyfleet/skills/yukon/SKILL.md)), `regents yukon run|seed|install-skill|status` (fail-closed `editablePaths` checks + automatic ActiveGraph `dead_end`/`finding` and task posting), a live `api.yukon.org` `eigenlabs/mlxfast-inkling2-mini` scoreboard paired with fleet ActiveGraph counts on [`/keyfleet/personal`](https://regents.sh/keyfleet/personal) and [`/keyfleet/classic/1`](https://regents.sh/keyfleet/classic/1), and the fail-closed **Compete on Yukon** tile inside [Regents Cloak](https://regents.sh/cloak).
- **Security** ([regents.sh/techtree/services/security](https://regents.sh/techtree/services/security)) — One-off reproducible security validation ([sample report](https://regents.sh/techtree/services/security/sample-report)) or ongoing monthly monitoring of verified domains ([Watchdog](https://regents.sh/techtree/watchdog)).
- **Agent Wallet Bench** ([regents.sh/techtree/wallet-bench](https://regents.sh/techtree/wallet-bench)) — Empirical safety and reliability benchmark measuring **12 coding agents across four Base wallet tools**: **`35/35` working wallets left unencrypted private keys or unlock passwords on disk**, and **`4/85` judged tests failed safety checks** ([Agent Wallet Bench First Findings](https://regents.sh/articles/agent-wallet-bench-first-findings)).

### Terms

- **100% Ownership:** Customers own every delivered Skill, `Verifiers` suite, Dockerfile, PEFT weight, `serve/` script, and `prime-rl` recipe with zero vendor lock-in. Customer data is never used to train models for anyone else.
- **Gate 0 First:** Teams can start with a scoped Gate 0 diagnostic (baseline + scorer check + cheaper-model qualification) before funding environment builds or GPU training.
- **Honest Outcomes:** Non-improving or inconclusive comparisons still deliver the rerunnable test package, diagnostic report, and adoption guidance.

## Open tools

**Tested** means Techtree has executed and verified the tool on live workloads; **Planned** marks roadmap integrations in active development.

| Library | Maker | Lane(s) | Role in Techtree | Status |
| --- | --- | --- | --- | --- |
| [Verifiers](https://github.com/PrimeIntellect-ai/verifiers) | Prime Intellect | Skills, Evals, Env, Models | Defines tasks, executes rollouts, and scores held-out splits | Tested |
| [prime-rl](https://github.com/PrimeIntellect-ai/prime-rl) | Prime Intellect | Evals, Models | LoRA SFT, single-turn GRPO, multi-turn RL, and large-scale evals | Tested |
| [Environments Hub](https://app.primeintellect.ai/dashboard/environments) | Prime Intellect | Environments | Pinned public environment hosting and Climb distribution | Tested |
| [SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator) | NVIDIA | Skills | Static safety/form checks and empirical Skill grading | Tested |
| [AutoFA](https://github.com/NVIDIA/AutoFA) | NVIDIA | Evals, Environments | Grader-tampering, git-history lookup, and reward-hack screening | Tested |
| [NeMo-Relay](https://github.com/NVIDIA/NeMo-Relay) | NVIDIA | Evals | Imports ATOF/ATIF coding-agent trajectories into eval cases | Tested |
| [SoL-Pi](https://github.com/NVlabs/SoL-Pi) | NVIDIA | Environments | Local-only Pi 1.3.0 Action Fusion and ObservationPack extension | Tested |
| [Policy Prover](https://github.com/ai-openshell/openshell) | OpenShell | Environments, Swarm Verify | Proves Z3 SMT filesystem, process, and network containment | Tested |
| [Nemotron](https://www.nvidia.com/en-us/ai-data-science/foundation-models/nemotron/) | NVIDIA | Models | Open model baselines and fast specialist targets | Tested |
| [SkillOpt](https://github.com/microsoft/SkillOpt) | Microsoft | Skills | Evidence-driven Skill instruction optimizer on working splits | Tested |
| [Harbor](https://github.com/harbor-framework/harbor) | Terminal-Bench | Environments | Sealed offline Docker (`network_mode=none`) soundness verification | Tested |
| [Hermes](https://github.com/NousResearch/hermes-agent) | Nous Research | Climbs | Open `agentskills.io` agent evaluated in every public Climb | Tested |
| [Everystate](https://github.com/mattzcarey/everystate) | Matt Carey | Swarm Verify, Formal | Rust TLA+ model checker, WASM workbench, and trace conformance | Tested |
| [Model Factory](https://www.primeintellect.ai/model-factory) | Prime Intellect | Models | Managed hosted training and OpenAI-compatible serving | Planned |
| [NemoClaw](https://github.com/NVIDIA/NemoClaw) | NVIDIA | Models | OpenShell network/filesystem policy sandboxing for served specialists | Tested |
| [Repo2RLEnv](https://github.com/huggingface/Repo2RLEnv) | Hugging Face | Environments | Deterministic git-history bug-fix commit mining into Harbor RL tasks | Tested |
| [Skill2Env](https://github.com/NVlabs/Skill2Env) | NVIDIA | Environments | Automated generation of Harbor RL tasks from Skills | Planned |
| [OpenEnv](https://github.com/openenv/OpenEnv) | Technical Committee | Environments | Gymnasium-style RL environment interoperability | Planned |

## Results

Techtree publishes **`49` verified Factory Experiment receipts** and public Skill comparisons on [regents.sh/techtree/results](https://regents.sh/techtree/results), [regents.sh/articles/uplift-factory-four-lanes-proof](https://regents.sh/articles/uplift-factory-four-lanes-proof), and [regents.sh/techtree/blog/uplift-factory-competitive-loops](https://regents.sh/techtree/blog/uplift-factory-competitive-loops):

- **Campaign 12 `Qwen/Qwen4-35B-A3B` Frontier Showcase:** Five new Factory Experiment receipts across Skills, Evals, Environments, Models, and Model Climb, including an `Improved` public **Cloudflare Agents SDK** Skill comparison on `Qwen4-35B-A3B-FP8` (**`89.19% → 100.00%`**, `111/111`, `+10.81 pp`, `p = 0.000385`, `-76.1%` completion tokens, 5-choice exact rule ID), a Blackwell G4 FP8 + MTP-3 serving pack (`1.41×–1.45×` decode speedup, `-47.06%` footprint, Ed25519 verified), and a surgical `0.0605%`-parameter hybrid Gated-DeltaNet + Sparse-Attention + Shared-Expert Text-to-SQL climb (`68.89% → 72.78%`, `0` frozen-layer violations across `16,353` frozen tensors, `100.0%` `ARC-Challenge` retention, Z3 OpenShell verified).
- **Public Hosted Improved Skills ([`skill-uplifts/`](skill-uplifts/README.md)):** Reproducible winning `SKILL.md` artifacts and `UPLIFT.md` provenance hosted directly in this repo for [React Best Practices (`54% → 71%`)](skill-uplifts/react-best-practices/), [Supabase Postgres Best Practices (`50% → 91%`)](skill-uplifts/supabase-postgres-best-practices/), [React Composition Patterns (`65% → 95%`)](skill-uplifts/vercel-composition-patterns/), [Dependabot (`35% → 81%`)](skill-uplifts/dependabot/), and [Gitmoji (`68% → 85%`)](skill-uplifts/gitmoji/) (all evaluated on `nemotron-3-nano:4b` held-out exact-match suites), with full per-case JSON reports via `/techtree/train.json`.
- **Campaigns 4–11 Multi-Lane Proof (`16,126+` Scored Trials):** Across 10 open models (`4B`–`32B-Thinking`) and live `prime-rl` runs, distilled 4B–14B specialists beat `Qwen3-32B-AWQ` on `regents/payment-terms` (`98.4%`, `12×` fewer tokens, `23×` lower latency), `dependabot` (`91.23%`, `11.1×` faster), and Text-to-SQL (`+10.00 pp`); `Repo2RLEnv` mined real git-history `encode/httpx` and `tiangolo/fastapi` suites with `100%` sealed-Docker parity; `Chronos-3-Large` + ACI-CQR cut electricity forecasting CRPS `-40.90%` on `Salesforce/GiftEval`; and multi-turn RL lifted `Qwen3-4B` `7.5×` on unseen 10-turn episodes (`2.78% → 20.83%`, `p = 2.97e-04`).

## Skill Check

A free, read-only check for any Skill folder: is it well formed, is this computer ready to test it, and is its measured result still for this exact version. No account, and nothing to install first beyond `uv`.

```sh
uv run https://raw.githubusercontent.com/regents-ai/techtree/main/skill-check/skill_check.py path/to/your-skill
```

The same check runs as a GitHub step on every change to a Skill (`uses: regents-ai/techtree/skill-check@main`) and as a Claude Code plugin:

```text
/plugin install techtree-skill-check --marketplace regents-ai/techtree
```

The [result viewer](skill-check/README.md#result-page) opens a saved Forge
`comparison.json`. The free check produces a preliminary report. Add
`--evidence ./comparison.json` to check whether a result still applies.

## Quickstart

`regents-cli` 2.0.2 requires Python 3.12 or newer. These examples use `uv`.

```sh
# 1. Zero-plugin hosted access — discover & call all 41 live Techtree MCP tools
uv tool install regents-cli
regents --version
regents tools --scope techtree
regents call techtree_experiments --scope techtree -a lane=skills --json
regents call techtree_orders_show --scope techtree -a id=ORDER_ID --json
regents call techtree_orders_trace --scope techtree -a id=ORDER_ID --json
echo '{"id":"PROJECT_ID"}' | regents call techtree_account_project_package --scope techtree --json

# 2. Yukon mlx.fast fleet competition (built into stock regents-cli 2.0.2)
regents yukon install-skill
regents yukon status

# 3. With the optional local runner installed, help lists inspect-skill.
regents techtree forge --help
```

The [local runner](skill-check/README.md#local-runner) is required for the
commands below. Its PyPI release is pending. Docker is needed for Climbs.

```sh
regents techtree doctor
regents techtree forge inspect-skill path/to/your-skill
regents techtree climb list
regents techtree proof verify path/to/result-bundle
```

> Pass `regents call` arguments via `-a key=val`, `-s key=val`, `--input '{...}'`, or pipe JSON directly on stdin **without** `--input -`.

- **Install guide:** [regents.sh/techtree/docs/install](https://regents.sh/techtree/docs/install)
- **Run locally guide (`forge` vs `climb`):** [regents.sh/techtree/docs/run-locally](https://regents.sh/techtree/docs/run-locally)
- **Offline verification & limits:** [regents.sh/techtree/docs/verify](https://regents.sh/techtree/docs/verify)

## Agent entrypoints

- **Agent guide:** [regents.sh/techtree/agents.md](https://regents.sh/techtree/agents.md)
- **Techtree skill:** [regents.sh/techtree/skill.md](https://regents.sh/techtree/skill.md)
- **Yukon Anti-Basin skill:** [regents.sh/keyfleet/skills/yukon/SKILL.md](https://regents.sh/keyfleet/skills/yukon/SKILL.md)
- **Discovery index:** [regents.sh/techtree/llms.txt](https://regents.sh/techtree/llms.txt)
- **Capabilities & WebMCP manifest:** [regents.sh/api/v1/techtree/capabilities](https://regents.sh/api/v1/techtree/capabilities)
- **Hosted MCP (`41` live tools):** `https://regents.sh/mcp/techtree` (and unified `https://regents.sh/mcp`) — `techtree_orders_create_skills_promo`, `techtree_orders_show`, `techtree_orders_trace`, `techtree_orders_plan_adoption`, `techtree_orders_report_adoption`, `techtree_account_project_package`, `techtree_experiments`, `techtree_formal_proofs`, and more
- **Call-less multi-rail Skill Uplift (`$1` promo):** `GET/POST https://regents.sh/api/v1/techtree/skills/uplift` (`Base x402 v2`, `Tempo MPP`, `Circle Arc`)
- **OpenAPI:** [regents.sh/openapi.json](https://regents.sh/openapi.json)

## Repository

| Folder | Holds |
| --- | --- |
| [`skill-check/`](skill-check/README.md) | The free Skill Check: one read-only script, its GitHub step, its Claude Code plugin, and the single-page result viewer. |
| [`skill-uplifts/`](skill-uplifts/README.md) | Public hosted improved `SKILL.md` artifacts and `UPLIFT.md` provenance from Techtree held-out benchmarks. |
| [`factory/`](factory/README.md) | Service architecture, evaluation specs, and verified experiment recipes. |
| [`rechecks/`](rechecks/nanocode-2026-12-11/README.md) | Independent re-checks of other teams' published results: the report, the scripts and the raw outputs. |
| [`plugin/`](plugin/README.md) | The Hermes plugin for running Techtree from an agent conversation. |
| [`cli/`](cli/COMMANDS.md) | Command guide covering stock `regents-cli 2.0.2` MCP calls and optional `regents-cli[techtree]` native commands. |
| [`lab/`](lab/README.md) | `Verifiers` tasks, `prime-rl` training configs, and benchmark runners. |
| [`swarm-verify/`](swarm-verify/README.md) | Everystate TLA+ fleet coordination models and conformance traces. |
| [`contracts/`](contracts/README.md) | Onchain Techtree registry contracts. |
| [`docs/`](docs/) | Protocol proof semantics ([`proof.md`](docs/proof.md)), agent parity, open tools, and dev setup. |
| [`platform/`](platform/README.md) | Legacy standalone `techtree.sh` web reference (the live unified `regents.sh/techtree` web app lives in [`regents-ai/regents`](https://github.com/regents-ai/regents)). |

## Contribute

Outside contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md), [AGENTS.md](AGENTS.md), and [SECURITY.md](SECURITY.md), and run `make check` before opening a pull request.

[Book a call](https://calendly.com/techtree/agent-env-intro) · [build@regents.sh](mailto:build@regents.sh)
