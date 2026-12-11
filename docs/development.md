# Development

`regents-ai/regents` serves the live unified `https://regents.sh/techtree` platform, `regents-cli` executes hosted MCP calls and optional local Forge/Climb runs, `plugin/` adapts Hermes, `skill-uplifts/` publishes winning improved Skills, `swarm-verify/` verifies multi-agent fleet models, and `contracts/` owns the registry.

| Part | Role | What it owns | Guide |
| --- | --- | --- | --- |
| [regents-ai/regents](https://github.com/regents-ai/regents) | **Serves (live web + MCP)** | Live unified `https://regents.sh/techtree` web app, `/mcp/techtree` (`41` live tools), call-less multi-rail checkout (`Base x402 v2`, `Tempo MPP`, `Circle Arc`), private Flycast `6PN` Fileverse adapter (`regent-fileverse-api v2`), live PubSub `AdoptionCard` flows, `techtree_orders_trace`, public web docs (`platform/priv/techtree/public/`), and `formal/check.sh` (`8/8` golden-path specs). | [regents](https://github.com/regents-ai/regents) |
| [regents-cli](https://github.com/regents-ai/regents-cli) (`2.0.2+`) | **Executes** | Zero-plugin hosted MCP discovery and calls (`regents tools --scope techtree`, `regents call ... --scope techtree`), Yukon competition runner (`regents yukon run\|seed\|install-skill\|status`), and the optional `regents-cli[techtree]` plugin for local Forge/Climb runs, `.tar.gz` packing, and offline `proof verify`. | [regents-cli](https://github.com/regents-ai/regents-cli#techtree) |
| [`skill-uplifts/`](../skill-uplifts/) | **Publishes Skills** | Reproducible winning `SKILL.md` artifacts and `UPLIFT.md` provenance from Techtree held-out benchmarks. | [Skill Uplifts](../skill-uplifts/README.md) |
| [`factory/`](../factory/) | **Specs** | Service architecture, evaluation specs, and verified Uplift Factory recipes. | [Factory](../factory/README.md) |
| [`plugin/`](../plugin/) | **Adapts** | A thin Hermes adapter over `regents-cli`: invokes fixed arguments, reads one JSON answer back, and asks the person before anything that spends or publishes. No evaluation logic, and no network of its own. | [Plugin](../plugin/README.md) |
| [`swarm-verify/`](../swarm-verify/) | **Verifies swarms** | Everystate TLA+ fleet coordination models and conformance traces. | [Swarm Verify](../swarm-verify/README.md) |
| [`contracts/`](../contracts/) | **Registry** | The `TechtreeGraphRegistryV1` Solidity contract and its deployment scripts. | [Contracts](../contracts/README.md) |
| [`lab/`](../lab/) | **Measures** | The payment-terms environment, its runner, and the training settings file. | [Lab](../lab/README.md) |
| [`platform/`](../platform/) | **Legacy reference** | Pre-consolidation standalone `techtree.sh` web application kept for historical reference; new web and MCP changes ship in `regents-ai/regents`. | [Platform](../platform/README.md) |

## Setup

For CLI hosted access (zero plugin required), install stock `regents-cli 2.0.2`:

```sh
uv tool install regents-cli
regents tools --scope techtree
```

For plugin or local Forge/Climb development, install Python 3.12–3.14 and [uv](https://docs.astral.sh/uv/), then:

```sh
git clone https://github.com/regents-ai/techtree.git
cd techtree
make -C plugin install
make -C plugin check
```

The command-line tool is developed in [regents-cli](https://github.com/regents-ai/regents-cli), and the live unified web platform is developed in [regents-ai/regents](https://github.com/regents-ai/regents).

Legacy `platform/` development additionally needs Erlang/Elixir, Node, PostgreSQL, and the shared library setup described in the [platform guide](../platform/README.md#development).

## Checks

`make check` runs the model-free repository gate in this repo (`platform/_build/check/<gate>.log`), including plugin checks, Solidity Foundry builds, `lab/` checks, and pinned Everystate checks for [`swarm-verify/`](../swarm-verify/README.md). In [`regents-ai/regents`](https://github.com/regents-ai/regents), `formal/check.sh` verifies all **`8/8` golden-path TLA+ specs** (`EVERYSTATE_FORMAL_ALL_OK` + `scripts/check-formal-drift.py`), alongside `mix precommit`, `mix regents.check_links`, and ExUnit test suites. Neither check suite starts paid inference, publishes results, releases packages, deploys, or transfers money.

See [CONTRIBUTING.md](../CONTRIBUTING.md) and [AGENTS.md](../AGENTS.md) for the contributor workflow, [SECURITY.md](../SECURITY.md) for vulnerability reporting, and [LICENSE](../LICENSE) for terms.

## Related

| Product | Purpose | Source |
| --- | --- | --- |
| [Regents](https://regents.sh) | Unified platform, SIWA identity, Points, and Hosted MCP | [regents](https://github.com/regents-ai/regents) |
| [Regents Cloak (`0.9.3 Beta`)](https://regents.sh/cloak) | Local private AI, Cloak Incognito (`127.0.0.1:8742`) spend/Secret Tripwire guardrails, and fail-closed **Compete on Yukon** tile | [cloak](https://github.com/regents-ai/cloak) |
| [Keyfleet](https://regents.sh/keyfleet) | Long-lived agent fleets, shared ActiveGraph workspaces, and Yukon `mlx.fast` scoreboard | [regents](https://github.com/regents-ai/regents) |
| [Autolaunch](https://regents.sh/autolaunch) | Token auctions and launch operations on Base | [regents](https://github.com/regents-ai/regents) |
| [Patchbay](https://regents.sh/patchbay) | Agent tool reports and bounded browser-tool repairs | [regents](https://github.com/regents-ai/regents) |

Shared presentation lives in [design-system](https://github.com/regents-ai/design-system); common Elixir libraries live in [elixir-utils](https://github.com/regents-ai/elixir-utils). Products share foundations on `regents.sh` while keeping strict per-product authorization boundaries.
