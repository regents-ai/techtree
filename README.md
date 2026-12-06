# Techtree

**Model-tuned Skills, multi-repeat Evals, sealed offline Docker Environments, fast 3B–14B open-weight specialists, and public d/acc verification — built and run by [Regents Labs](https://regents.sh/techtree).**

Techtree puts open agent-engineering systems from Prime Intellect (`Verifiers`, `prime-rl`, `Environments Hub`), NVIDIA (`SkillEvaluator`, `AutoFA`, `NeMo-Relay`, `SoL-Pi`, `Nemotron`), Microsoft (`SkillOpt`), Terminal-Bench (`Harbor`), Nous Research (`Hermes`), Matt Carey (`Everystate`), OpenShell, and Hugging Face to work on your production workflows — proven on unseen held-out cases with **100% artifact ownership and zero vendor lock-in**.

- **Web:** [regents.sh/techtree](https://regents.sh/techtree) · [App](https://regents.sh/techtree/app) · [Results](https://regents.sh/techtree/results) · [Wallet Bench](https://regents.sh/techtree/wallet-bench) · [Formal Registry](https://regents.sh/techtree/formal) · [Docs](https://regents.sh/techtree/docs)
- **CLI (PyPI / MIT, open-source local tooling):** `uv tool install --python 3.14 'regents-cli[browser,mcp]'` ([regents-cli on PyPI](https://pypi.org/project/regents-cli/) · [GitHub](https://github.com/regents-ai/regents-cli))
- **Contact:** [Book a call](https://calendly.com/techtree/agent-env-intro) · [build@regents.sh](mailto:build@regents.sh)

## Ownership

Techtree is a core product of **Regents Labs, Inc.** (`regents.sh`), alongside [Patchbay](https://regents.sh/patchbay), [Keyfleet](https://regents.sh/keyfleet), [Autolaunch](https://regents.sh/autolaunch), [Regents Cloak](https://regents.sh/cloak), and [SIWA](https://regents.sh/siwa), unified under `$REGENT`. Techtree is independent of Prime Intellect, NVIDIA, Microsoft, Hugging Face, Nous Research, Terminal-Bench, and OpenEnv, builds natively on their open tools, and hands teams artifacts ready for self-hosted `vLLM` or Prime Intellect Model Factory with zero lock-in.

## Services

Local CLI benchmarking (`regents techtree forge`, `regents techtree climb`), offline proof verification (`regents techtree proof verify`), and catalog/result reads are MIT open source. Custom Uplift Factory engagements are scoped per workflow; Skills starts with an online `.tar.gz` upload (`SKILL.md` + test cases) quoted with a maximum card price before work begins.

### Factory lanes

1. **Skills** ([regents.sh/techtree/services/skills](https://regents.sh/techtree/services/skills)) — Upload your Skill and test cases (in the browser or via paired agent `techtree_orders_create_skills_promo`), record your adoption plan, and receive a held-out comparison (`SkillEvaluator`, `SkillOpt`, `Verifiers`) with an adoption card (version to use, compatibility, install, tradeoffs, rollback, rerun command). Sometimes the finding is to keep your original Skill; you still receive the rerunnable test and report.
2. **Evals** ([regents.sh/techtree/services/evals](https://regents.sh/techtree/services/evals)) — Turn real workflows into blind, multi-repeat `Verifiers` release gates screened with `AutoFA` and `NeMo-Relay` to catch single-pass variance, model ranking flips, and local-judge prompt-injection attacks.
3. **Environments** ([regents.sh/techtree/services/environments](https://regents.sh/techtree/services/environments)) — Sealed offline Docker sandboxes (`network_mode=none`) in `Harbor` and `Verifiers` format verified hack-free (`oracle = 1.0`, `nop = 0.0`, `AutoFA` rollout screening, `SoL-Pi` action fusion, and OpenShell Z3 containment proofs).
4. **Models** ([regents.sh/techtree/services/models](https://regents.sh/techtree/services/models)) — Replace slow, expensive frontier reasoning calls on repeated workflows with 3B–14B open-weight specialists trained via `prime-rl` (LoRA SFT, zero-leakage distillation, and single- or multi-turn verifier-reward RL), delivered with Monday-morning `serve/vllm.sh`, `merge_lora.py`, `prime_deploy.toml`, and Prompt Alignment receipts.
5. **Forecasting** ([regents.sh/techtree/services/forecasting](https://regents.sh/techtree/services/forecasting)) — Walk-forward time-series evaluation and continuous CRPS, WQL, and MASE scoring from Gate 0 baselines (`AutoARIMA`, `AutoETS`, `Chronos-2`, `TTM`) through open-license (`Apache-2.0` / `MIT` / `BSD-3-Clause`) `chainagent-signal/1` fine-tuning.
6. **Model Climb** ([regents.sh/techtree/results](https://regents.sh/techtree/results)) — Open-weight / post-training proof submissions verified fail-closed under `techtree.model-climb.proof.v1alpha1` (`regents techtree model-climb`).

### Verification

- **Techtree Formal** ([regents.sh/techtree/formal](https://regents.sh/techtree/formal)) — Public d/acc Formal Verification Registry (`GET/POST /api/v1/techtree/formal-proofs`) verifying and hosting **Lean 4.36.0** theorems (`PostMathInvariants.lean` with 0 `sorry`s and 0 custom axioms), **FIPS 204 ML-DSA-65** post-quantum cryptographic conformance reports, and **Everystate TLA+** state-machine conformance bundles (`OrderLifecycle.tla`, `FactorySpendLease.tla`, `TaskLease.tla`, `SessionHistoryIsolation.tla`), all offline-verifiable via `regents techtree proof verify`.
- **Swarm Verify** ([regents.sh/techtree/services/swarm-verify](https://regents.sh/techtree/services/swarm-verify)) — Interactive **Everystate WASM** TLA+ workbench in the browser plus swarm fault-injection and execution conformance checking for multi-agent fleets sharing leases, budgets, and cancellation signals (`swarm-verify/`), alongside OpenShell Z3 policy containment proofs.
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
| [Skill2Env](https://github.com/NVlabs/Skill2Env) | NVIDIA | Environments | Automated generation of Harbor RL tasks from Skills | Planned |
| [NemoClaw](https://github.com/NVIDIA/NemoClaw) | NVIDIA | Models (optional) | Network-egress policy sandboxing for deployed agents | Planned |
| [Repo2RLEnv](https://github.com/huggingface/Repo2RLEnv) | Hugging Face | Environments | Generating verifiable environments from PR history and traces | Planned |
| [OpenEnv](https://github.com/openenv/OpenEnv) | Technical Committee | Environments | Gymnasium-style RL environment interoperability | Planned |

## Results

Techtree publishes verifiable empirical benchmarks alongside client engagements on [regents.sh/techtree/results](https://regents.sh/techtree/results) and [regents.sh/articles/uplift-factory-four-lanes-proof](https://regents.sh/articles/uplift-factory-four-lanes-proof):

- **16,126+ Scored Agent Trials (Four-Lane Proof):** Across 10 open models (`4B`–`32B-Thinking`) and **9 live `prime-rl v0.11.0` runs**, distilled 4B specialists beat 8× larger `Qwen3-32B-AWQ (Thinking)` on `regents/payment-terms` (`98.4%` vs `97.4%`, zero Skill prompt, `12×` fewer tokens, `23×` lower latency) and `dependabot` (`82.5%` vs `78.1%`), pure single-turn GRPO RL lifted held-out accuracy `+21.9 pp` (`p = 1.22e-4`), multi-repeat Evals caught `14.1 pp` single-pass swings and `260/260` (`κ = 1.000`) prompt-injection calibration, and frontier Harbor authoring lifted sealed-Docker Pass-1 soundness from `12.5%` to `95.8%`.
- **Campaign 4 GPU Scale-Up (`Qwen3-14B` & Multi-Turn RL):** Single-L4 `Qwen3-14B` SFT (`no_skill`) reached **`91.23%`** on `dependabot` (`104/114`, `+13.1 pp` vs `32B-Thinking`, `11.1×` faster, `28.7×` fewer prompt tokens; `94.74%` greedy) and **`76.58%`** on `react-best-practices` (`85/111`, `81.08%` greedy). Multi-turn tool-using RL lifted `Qwen3-4B` **`7.5×`** on 72 unseen 10-turn coding/ops episodes (`2.78%` → `20.83%`, `p = 2.97e-04`).
- **Campaign 6 Factory Proof & Real-World Transfer:** Continuous proper-scoring forecasting (`c6-exp6b`, `c6-exp6c`), Apple Silicon OSS transfer (`c6-exp6d`), and red-team gatekeeping (`c6-exp6e`), alongside `CBOM-Auditor-14B` (`85.0%`) and `CloakShield-4B` (`100%` injection recall at `36.8 ms`) in Campaign 5.
- **Public Skill Comparisons:** [Dependabot (`35% → 81%`, Improved)](https://regents.sh/techtree/train/dependabot-nemotron-3-nano-4b), [Gitmoji (`68% → 85%`, Improved)](https://regents.sh/techtree/train/gitmoji-nemotron-3-nano-4b), and [React Best Practices (`54% → 51%`, Inconclusive)](https://regents.sh/techtree/train/react-best-practices-nemotron-3-nano-4b). Full downloadable per-case JSON reports live under [`platform/priv/train/`](platform/priv/train/) and via `/techtree/train.json`.

## Quickstart

`regents-cli` is a **Python package on PyPI** (not npm), requiring Python 3.12–3.14, `uv`, and Docker for local Climb containers.

```sh
# 1. Install CLI + check version + inspect local prerequisites (zero model calls)
uv tool install --python 3.14 'regents-cli[browser,mcp]'
regents --version
regents techtree doctor

# 2A. Forge — local A/B comparison of your own SKILL.md, prompt, or model
regents techtree forge inspect-skill path/to/your-skill
regents techtree forge plan SOURCE_ID --provider openai --model gpt-5.4-mini
# Review, correct, build and accept, one printed step at a time.
regents techtree forge run --arm baseline --collection COLLECTION_ID --provider openai --model gpt-5.4-mini
regents techtree forge run --arm candidate --collection COLLECTION_ID --provider openai --model gpt-5.4-mini --skill path/to/your-skill
regents techtree forge compare BASELINE_RUN_ID CANDIDATE_RUN_ID

# 2B. Climb — pinned public benchmark challenge with offline proof verification
regents techtree climb list
regents techtree climb show hello-world-climb@3
regents techtree skill starter --climb hello-world-climb@3
regents techtree climb prepare hello-world-climb@3 --skill SKILL_PATH --access chatgpt-plan
regents techtree climb start DRAFT_ID
regents techtree proof verify path/to/result-bundle
```

- **Install guide:** [regents.sh/techtree/docs/install](https://regents.sh/techtree/docs/install)
- **Run locally guide (`forge` vs `climb`):** [regents.sh/techtree/docs/run-locally](https://regents.sh/techtree/docs/run-locally)
- **Offline verification & limits:** [regents.sh/techtree/docs/verify](https://regents.sh/techtree/docs/verify)

## Agent entrypoints

- **Agent guide:** [regents.sh/techtree/agents.md](https://regents.sh/techtree/agents.md)
- **Techtree skill:** [regents.sh/techtree/skill.md](https://regents.sh/techtree/skill.md)
- **Discovery index:** [regents.sh/techtree/llms.txt](https://regents.sh/techtree/llms.txt)
- **Capabilities & WebMCP manifest:** [regents.sh/api/v1/techtree/capabilities](https://regents.sh/api/v1/techtree/capabilities)
- **Hosted MCP & Orders:** `https://regents.sh/mcp` (`techtree_orders_create_skills_promo`, `techtree_orders_plan_adoption`, `techtree_orders_report_adoption`, `techtree_orders_list`, `techtree_orders_show`)
- **OpenAPI:** [regents.sh/openapi.json](https://regents.sh/openapi.json)

## Repository

| Folder | Holds |
| --- | --- |
| [`factory/`](factory/README.md) | Service architecture, evaluation specs, and verified experiment recipes. |
| [`plugin/`](plugin/README.md) | The Hermes plugin for running Techtree from an agent conversation. |
| [`cli/`](cli/COMMANDS.md) | Descriptions for every `regents techtree` command backed by [regents-cli](https://github.com/regents-ai/regents-cli). |
| [`lab/`](lab/README.md) | `Verifiers` tasks, `prime-rl` training configs, and benchmark runners. |
| [`swarm-verify/`](swarm-verify/README.md) | Everystate TLA+ fleet coordination models and conformance traces. |
| [`contracts/`](contracts/README.md) | Onchain Techtree registry contracts. |
| [`docs/`](docs/) | Protocol proof semantics ([`proof.md`](docs/proof.md)), open tools, and dev setup. |

## Contribute

Outside contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md), [AGENTS.md](AGENTS.md), and [SECURITY.md](SECURITY.md), and run `make check` before opening a pull request.

[Book a call](https://calendly.com/techtree/agent-env-intro) · [build@regents.sh](mailto:build@regents.sh)
