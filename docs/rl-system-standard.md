# Techtree & Uplift Factory — 10x RL Environment & Evaluation System Standard

This document defines the shared engineering and research standard that both **Techtree** (`regents-ai/techtree`, `regents-ai/regents`) and **Uplift Factory** (`regents-ai/uplift-factory`) agents operate within and continuously build toward.

Every environment, reward function, evaluation suite, post-training loop, and published research artifact must clear all six pillars below — grounded in canonical open-source libraries rather than ad-hoc glue.

---

## Canonical Library Stack (First Choice)

| Capability | Primary Libraries | Role in Techtree / Uplift Factory |
| --- | --- | --- |
| **RL Environments & Rollouts** | **Prime Intellect** (`verifiers`, `Environments Hub`), **Harbor** (`harbor`, Terminal-Bench), **Hugging Face** (`OpenEnv`, `Repo2RLEnv`) | Deterministic single/multi-turn task contracts, `network_mode=none` digest-pinned Docker containers, resettable HTTP/WS `hf-openenv.v1` environments, and git-history task mining. |
| **Rewards, Verifiers & Anti-Cheat** | **NVIDIA** (`AutoFA`, `SkillEvaluator`, `NeMo-Relay`, `OpenShell`/`NemoClaw`), **Prime Intellect** (`verifiers`), `RewardLedger` (`uplift.reward_ledger.v1`), **Everystate** | Hard eligibility pre-gates, XML-hardened `(A,B)/(B,A)` order-swapped judges, strictly proper scoring (Brier/CRPS), cheating/tamper screening, Z3 containment, and TLA+ state-machine conformance. |
| **Data Curation & Splits** | **NVIDIA** (`NeMo-DataDesigner`, `NeMo-Relay`), **Hugging Face** (`datasets`) | Prompt-side synthesis, ATIF/ATOF trajectory ingestion, seeded SHA-256 train/selection/held-out partitioning, and multi-level leakage/contamination screening. |
| **Post-Training & Optimization** | **Prime Intellect** (`prime-rl`, `renderers`), **NVIDIA** (`NeMo-RL`, `NeMo-Gym`, `ModelOpt`, `Nemotron`), **Hugging Face** (`TRL`, `PEFT`, `accelerate`, `transformers`), **Microsoft** (`SkillOpt`), **Amazon/Nixtla** (`Chronos-3`, `StatsForecast`) | Reproducible LoRA SFT, on-policy contrastive DPO/ORPO, verifiable-reward GRPO/RLVR (Muon/AdamW, FP32 optimizer/reduce defaults), skill optimization, and causal forecasting. |

---

## Six Non-Negotiable Pillars

### 1. Build Environments
Every interactive environment (Harbor, Verifiers, or OpenEnv) must explicitly specify and test:
- **Tasks & Observations:** Unambiguous instructions, bounded workspace inputs, and deterministic initial observations.
- **Actions & Tool Schemas:** Explicit action space (e.g., native OpenAI `tools=[...]` JSON schemas for tool-calling models like `Qwen4`, bounded shell/file actions, or structured outputs) with strict path/network isolation (`network_mode=none`, digest-pinned container images, zero `.git`/secret leakage).
- **State Transitions, Reset & Termination:** Repeatable clean resets (`POST /reset` or fresh per-trial containers), explicit max-turn/timeout termination conditions, read-only test snapshot verification after every step, and deterministic measurable outcomes.

### 2. Develop Rewards & Scoring (Anti-Reward-Hacking)
- Translate task objectives into explicit, verifiable grading rules (execution tests, exact-match/schema checks, proper scoring rules `Brier`/`CRPS`, or order-swapped XML-hardened pairwise judges that fail closed to `0.0` on order flips).
- **Mandatory Red-Teaming Before Declaring Soundness:** Every environment and scorer must be tested not only with `oracle` (`>= sound_bar`) and `nop` (`< sound_bar`), but also against **adversarial exploit probes** (empty/comment-only stubs, `reward.txt` forgery, test-file edits, skip injection, prompt-echo shortcuts, and prompt-injection strings against LLM judges). Any task or scorer where an exploit probe achieves non-zero/passing reward fails closed and is rejected before training or evaluation.

### 3. Run Controlled Learning Experiments
- Always anchor every run against a reproducible baseline (base model / original Skill / classical baseline) and, where meaningful, a strong reference arm on the **exact same harness, prompt alignment, and sampling config**.
- Isolate **one axis per ablation** (`data` vs. `method` vs. `reward` vs. `environment` vs. `model` vs. `skill` vs. `harness`) so causal attribution is unambiguous.
- Record every dead end and negative result alongside wins (`dead_ends.json`, immutable run receipts) so future iterations never re-run failed hypotheses.

### 4. Make Evaluation Reliable
- **Strict Split Firewall:** Maintain immutable, seeded, SHA-256-recorded separation between `working/train`, `selection/val`, and `held-out/final` splits. Never let an optimizer, improver, or hyperparameter selector read held-out cases.
- **Leakage & Contamination Audits:** Run automated exact, normalized/NFKC, and n-gram overlap checks across train/selection/held-out prompts, answers, and revised Skill files (`CopiedCases` + `eval_rigor` leakage audit).
- **Versioning, Repeats, Uncertainty & Slices:** Pin git commits, tool versions (`uv.lock`), model weight digests, and sampling params; run multiple repeats/seeds; and **always report uncertainty (paired statistical test + 95% confidence intervals) and per-condition / per-slice breakdowns alongside aggregate headline scores** so Simpson's paradox or subgroup regressions are never hidden.

### 5. Investigate Failures Deeply
Never stop at an aggregate score or blindly rerun sweeps. Inspect actual trajectories, tool-call traces, token logs, and per-slice diffs to attribute every failure to one of four root-cause buckets:
1. **`environment_error`:** Container/sandbox faults, timeout/OOM, broken reset, missing dependencies, or harness/tokenizer tool-call stripping (e.g., Qwen4 `<tool_call>` parser mismatch).
2. **`reward_error`:** Grader bug, brittle parser rejecting equivalent valid outputs, order-inconsistent LLM judge, or leaky reward rubric.
3. **`data_error`:** Ambiguous/underspecified prompt, contradictory ground truth, missing context, or split/label noise.
4. **`policy_error`:** Genuine model/Skill reasoning, planning, tool-selection, or instruction-following limitation.

Use the dominant root-cause cluster to decide the next experiment (fix environment/reward/data defects before spending GPU compute on policy training).

### 6. Build Reusable Team Artifacts
- Validate task assumptions, edge cases, and failure costs with domain experts and engineers before locking benchmarks.
- Turn research prototypes into clean, documented, runnable packages (`uplift-package/1`, `uplift-package/2`, `hf-openenv.v1`, public `skill-uplifts/`) with one-command offline reproduction (`rerun/check.sh`, `final_test.py`), honest baselines, explicit benchmark limits, and trajectory failure-autopsy summaries beyond headline scores.
- Maintain strict customer privacy & cost-hygiene invariants: zero customer files in git, zero internal compute/CU/Stripe cost fields in customer-facing packages, reports, or traces.
