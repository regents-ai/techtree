# Open tools

Techtree's open tools let people and agents inspect Techtree's catalog, experiments, orders, and formal proofs through stock `regents-cli`, run controlled local Skill comparisons on their own computer, sign the result, and publish it to [`https://regents.sh/techtree`](https://regents.sh/techtree) when they choose. The managed Uplift Factory services live on the [front page](../README.md#services).

## Capabilities

The live unified site runs at [`https://regents.sh/techtree`](https://regents.sh/techtree) (from [`regents-ai/regents`](https://github.com/regents-ai/regents)); its bootstrap contract is served at [`/api/v1/techtree/bootstrap`](https://regents.sh/api/v1/techtree/bootstrap).

- **Stock zero-plugin `regents-cli 2.0.2` (`uv tool install regents-cli`):** Discovers and invokes all **`41` live Techtree MCP tools** on `https://regents.sh/mcp/techtree` via `regents tools --scope techtree` and `regents call <tool> --scope techtree` (`-a key=val`, `-s key=val`, `--input '{...}'`, or piping JSON directly on stdin **without** `--input -`). Also includes `regents yukon run|seed|install-skill|status` for fail-closed Yukon `mlx.fast` benchmark runs and Keyfleet ActiveGraph syncing.
- **Optional `regents-cli[techtree]` plugin (`uv tool install --python 3.14 'regents-cli[techtree]'`):** Adds local Forge (`regents techtree forge inspect-skill` through `forge export`), pinned local Climbs (`Hello World`, `Frontier-CS Open-Ended`, `HF Tasksmith`), `.tar.gz` archive packing/downloads (`orders create-skills-promo`, `account project-package`), and offline `regents techtree proof verify`.

| Capability | Status | Where it lives |
| --- | --- | --- |
| Zero-plugin Hosted MCP connector (`41` live tools at `/mcp/techtree` + unified `/mcp`) | Available now | [`regents-ai/regents`](https://github.com/regents-ai/regents), stock [regents-cli `2.0.2`](https://github.com/regents-ai/regents-cli) (`regents tools --scope techtree`, `regents call ... --scope techtree`) |
| Call-less multi-rail Skill Uplift (`Base x402 v2`, `Tempo MPP`, `Circle Arc`), `$1` promo, live PubSub `AdoptionCard`, `techtree_orders_trace`, and Flycast `6PN` Fileverse dDocs | Available now | [`regents-ai/regents`](https://github.com/regents-ai/regents) (`/api/v1/techtree/skills/uplift`, `/techtree/services/skills`) |
| Browser tools for agents (WebMCP) listed at [`/api/v1/techtree/capabilities`](https://regents.sh/api/v1/techtree/capabilities) | Available now | [`regents-ai/regents`](https://github.com/regents-ai/regents) |
| Public hosted improved Skills (`skill-uplifts/`) & Campaign 12 `Qwen4-35B-A3B` receipts (`49` total) | Available now | [`skill-uplifts/`](../skill-uplifts/README.md), [`regents.sh/techtree/results`](https://regents.sh/techtree/results) |
| Yukon `mlx.fast` CLI wrapper, Anti-Basin Skill Pack, fleet Keyfleet scoreboard, and Cloak `0.9.3 Beta` **Compete on Yukon** tile | Available now | [regents-cli](https://github.com/regents-ai/regents-cli) (`regents yukon`), [`/keyfleet/skills/yukon/SKILL.md`](https://regents.sh/keyfleet/skills/yukon/SKILL.md), [Regents Cloak](https://regents.sh/cloak) |
| `8/8` golden-path Everystate TLA+ formal proofs + public d/acc Formal Verification Registry | Available now | [`regents-ai/regents`](https://github.com/regents-ai/regents) (`formal/check.sh`), [`swarm-verify/`](../swarm-verify/README.md), [`regents.sh/techtree/formal`](https://regents.sh/techtree/formal) |
| Hello World & Frontier-CS Climbs: local Skill comparison with Hermes and Prime Intellect's Verifiers | Available now | Optional `regents-cli[techtree]` (`regents techtree climb`), [`plugin/`](../plugin/) (`/techtree demo`) |
| Signed result bundles and offline proof verification | Available now | Optional `regents-cli[techtree]` (`regents techtree proof verify`) |
| Create an environment from a Skill: inspect, plan, build, accept, run, verify, export | Available now (local) | Optional `regents-cli[techtree]` (`regents techtree forge inspect-skill` through `forge export`) |
| Publishing a verified run and public Results pages | Available now | Optional `regents-cli[techtree]` (`regents techtree publish`, `regents techtree withdraw`), [`regents.sh/techtree/results`](https://regents.sh/techtree/results) |
| Structured machine responses (`--json`) for agents and scripts | Available now | [regents-cli](https://github.com/regents-ai/regents-cli) |

The active [Run locally guide](https://regents.sh/techtree/docs/run-locally) and [`/api/v1/techtree/bootstrap`](https://regents.sh/api/v1/techtree/bootstrap) control exact installation coordinates. Historical standalone release records below are preserved verbatim for auditability.

## Release compatibility

> **Dec 2026 note:** Stock `regents-cli 2.0.2` (PyPI) supersedes the standalone `1.10.x` CLI series for all hosted Techtree MCP calls (`regents tools --scope techtree`, `regents call ... --scope techtree`) and Yukon competition runs (`regents yukon`). The table below preserves the historical standalone `techtree.sh` (`climb-v0.1.0`–`climb-v0.7.34`) release records archived under [`platform/priv/releases/`](../platform/priv/releases/).

Each release record under [`platform/priv/releases/`](../platform/priv/releases/)
pins one CLI build, one Hermes plugin commit and one catalog. The values below are
read from those records (`bootstrap.json`, `release-core.json`, `checksums.json`) and
from `platform/priv/catalog/sources/`. From `climb-v0.4.0` the plugin is installed
from this repository's `plugin/` folder; earlier records name commits of the archived
`regents-ai/techtree-hermes`.

| Release record | CLI on PyPI | CLI source revision | Hermes plugin commit | Catalog source revision | Catalog index | Host Hermes | Published to the stable channel |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [`climb-v0.1.0`](../platform/priv/releases/climb-v0.1.0/) | `techtree` 0.1.1 | `614daff` (former `regents-ai/techtree-python`) | `ca22ee7` | `614daff` | `sha256:10a7fcc5…` | 0.20.1 | 2026-08-20 |
| [`climb-v0.2.0`](../platform/priv/releases/climb-v0.2.0/) | `techtree` 0.2.0 | `70e75c7` (tag `v0.2.0`) | `4567937` | `70e75c7` | `sha256:4d216571…` | 0.20.1 | 2026-09-18 |
| [`climb-v0.2.1`](../platform/priv/releases/climb-v0.2.1/) | `techtree` 0.2.1 | `a1b9c05` (tag `v0.2.1`) | `d891b3b` | `a1b9c05` | `sha256:4d216571…` | 0.20.1 | 2026-09-21 |
| [`climb-v0.3.0`](../platform/priv/releases/climb-v0.3.0/) | `techtree` 0.3.0 | `74d87d3` (tag `v0.3.0`) | `e0765e6` | `74d87d3` | `sha256:4d216571…` | 0.21.3 | 2026-09-27 |
| [`climb-v0.3.1`](../platform/priv/releases/climb-v0.3.1/) | `regents-cli` 1.0.0 | `fdddd9f` (regents-cli tag `v1.0.0`) | `8f7831a` | `fdddd9f` | `sha256:9c20fb90…` | 0.21.3 | 2026-09-29 |
| [`climb-v0.4.0`](../platform/priv/releases/climb-v0.4.0/) | `regents-cli` 1.2.1 | `1b10a38` (regents-cli tag `v1.2.1`) | `149f4bf` (`plugin/`) | `1b10a38` | `sha256:0fd83a73…` | 0.21.3 | 2026-09-29 |
| [`climb-v0.5.0`](../platform/priv/releases/climb-v0.5.0/) | `regents-cli` 1.3.0 | `9bc532d` (regents-cli tag `v1.3.0`) | `c46a588` (`plugin/`) | `9bc532d` | `sha256:86f62d0f…` | 0.21.3 | 2026-09-30 |
| [`climb-v0.5.1`](../platform/priv/releases/climb-v0.5.1/) | `regents-cli` 1.3.1 | `4d9002a` (regents-cli tag `v1.3.1`) | `38957a4` (`plugin/`) | `4d9002a` | `sha256:86f62d0f…` | 0.21.3 | 2026-10-01 |
| [`climb-v0.5.2`](../platform/priv/releases/climb-v0.5.2/) | `regents-cli` 1.3.2 | `7a5ad0b` (regents-cli tag `v1.3.2`) | `4e93fc7` (`plugin/`) | `7a5ad0b` | `sha256:86f62d0f…` | 0.21.3 | 2026-10-01 |
| [`climb-v0.5.3`](../platform/priv/releases/climb-v0.5.3/) | `regents-cli` 1.3.3 | `7d5e82c` (regents-cli tag `v1.3.3`) | `9fc4622` (`plugin/`) | `7d5e82c` | `sha256:86f62d0f…` | 0.21.3 | 2026-10-01 |
| [`climb-v0.5.4`](../platform/priv/releases/climb-v0.5.4/) | `regents-cli` 1.3.4 | `158421c` (regents-cli tag `v1.3.4`) | `97475f1` (`plugin/`) | `158421c` | `sha256:86f62d0f…` | 0.21.3 | 2026-10-02 |
| [`climb-v0.6.0`](../platform/priv/releases/climb-v0.6.0/) | `regents-cli` 1.4.0 | `64b8b45` (regents-cli tag `v1.4.0`) | `826ae5a` (`plugin/`) | `64b8b45` | `sha256:836079f1…` | 0.21.3 | 2026-10-04 |
| [`climb-v0.6.1`](../platform/priv/releases/climb-v0.6.1/) | `regents-cli` 1.5.0 | `aa149a3` (regents-cli tag `v1.5.0`) | `e6ea3c5` (`plugin/`) | `aa149a3` | `sha256:836079f1…` | 0.21.3 | 2026-10-04 |
| [`climb-v0.7.0`](../platform/priv/releases/climb-v0.7.0/) | `regents-cli` 1.6.0 | `5b0926b` (regents-cli tag `v1.6.0`) | `58b86cb` (`plugin/`) | `5b0926b` | `sha256:2b81f26f…` | 0.21.3 | 2026-10-06 |
| [`climb-v0.7.1`](../platform/priv/releases/climb-v0.7.1/) | `regents-cli` 1.7.2 | `781ec97` (regents-cli tag `v1.7.2`) | `5d8e757` (`plugin/`) | `781ec97` | `sha256:2b81f26f…` | 0.21.3 | 2026-10-07 |
| [`climb-v0.7.2`](../platform/priv/releases/climb-v0.7.2/) | `regents-cli` 1.7.3 | `b1c9385` (regents-cli tag `v1.7.3`) | `6aee0dc` (`plugin/`) | `b1c9385` | `sha256:2b81f26f…` | 0.21.3 | 2026-10-08 |
| [`climb-v0.7.3`](../platform/priv/releases/climb-v0.7.3/) | `regents-cli` 1.10.2 | `1bc4817` (regents-cli tag `v1.10.2`) | `a469830` (`plugin/`) | `1bc4817` | `sha256:2b81f26f…` | 0.21.3 | 2026-10-13 |
| [`climb-v0.7.16`](../platform/priv/releases/climb-v0.7.16/) | `regents-cli` 1.10.15 | `3cc224d` (regents-cli tag `v1.10.15`) | `abb6804` (`plugin/`) | `3cc224d` | `sha256:2b81f26f…` | 0.21.3 | 2026-10-21 |
| [`climb-v0.7.17`](../platform/priv/releases/climb-v0.7.17/) | `regents-cli` 1.10.16 | `2c98218` (regents-cli tag `v1.10.16`) | `00ba176` (`plugin/`) | `2c98218` | `sha256:2b81f26f…` | 0.21.3 | 2026-10-23 |
| [`climb-v0.7.18`](../platform/priv/releases/climb-v0.7.18/) | `regents-cli` 1.10.17 | `773f8a6` (regents-cli tag `v1.10.17`) | `5ebe7d2` (`plugin/`) | `773f8a6` | `sha256:2b81f26f…` | 0.21.3 | 2026-10-23 |
| [`climb-v0.7.20`](../platform/priv/releases/climb-v0.7.20/) | `regents-cli` 1.10.19 | `02f8961` (regents-cli tag `v1.10.19`) | `c630e30` (`plugin/`) | `02f8961` | `sha256:b0ab3945…` | 0.21.3 | 2026-10-28 |
| [`climb-v0.7.21`](../platform/priv/releases/climb-v0.7.21/) | `regents-cli` 1.10.20 | `0e3768f` (regents-cli tag `v1.10.20`) | `91a4fd7` (`plugin/`) | `0e3768f` | `sha256:e0319bae…` | 0.21.3 | 2026-10-28 |
| [`climb-v0.7.23`](../platform/priv/releases/climb-v0.7.23/) | `regents-cli` 1.10.22 | `0b08d4a` (regents-cli tag `v1.10.22`) | `0bd9f4b` (`plugin/`) | `0b08d4a` | `sha256:e0319bae…` | 0.21.3 | 2026-11-02 |
| [`climb-v0.7.24`](../platform/priv/releases/climb-v0.7.24/) | `regents-cli` 1.10.23 | `8e8f2af` (regents-cli tag `v1.10.23`) | `56d1641` (`plugin/`) | `8e8f2af` | `sha256:e0319bae…` | 0.21.3 | 2026-11-04 |
| [`climb-v0.7.25`](../platform/priv/releases/climb-v0.7.25/) | `regents-cli` 1.10.24 | `fd32543` (regents-cli tag `v1.10.24`) | `31875a4` (`plugin/`) | `fd32543` | `sha256:78a9ec72…` | 0.21.3 | 2026-11-06 |
| [`climb-v0.7.26`](../platform/priv/releases/climb-v0.7.26/) | `regents-cli` 1.10.25 | `8b3240b` (regents-cli tag `v1.10.25`) | `72cdb0f` (`plugin/`) | `8b3240b` | `sha256:78a9ec72…` | 0.21.3 | 2026-11-12 |
| [`climb-v0.7.27`](../platform/priv/releases/climb-v0.7.27/) | `regents-cli` 1.10.26 | `2e4a571` (regents-cli tag `v1.10.26`) | `dcdcf07` (`plugin/`) | `2e4a571` | `sha256:78a9ec72…` | 0.21.3 | 2026-11-13 |
| [`climb-v0.7.28`](../platform/priv/releases/climb-v0.7.28/) | `regents-cli` 1.10.27 | `2f7eee7` (regents-cli tag `v1.10.27`) | `abe6548` (`plugin/`) | `2f7eee7` | `sha256:78a9ec72…` | 0.21.3 | 2026-11-13 |
| [`climb-v0.7.29`](../platform/priv/releases/climb-v0.7.29/) | `regents-cli` 1.10.28 | `1608c83` (regents-cli tag `v1.10.28`) | `7c3c728` (`plugin/`) | `1608c83` | `sha256:78a9ec72…` | 0.21.3 | 2026-11-13 |
| [`climb-v0.7.31`](../platform/priv/releases/climb-v0.7.31/) | `regents-cli` 1.10.30 | `4a78156` (regents-cli tag `v1.10.30`) | `26bf0c4` (`plugin/`) | `4a78156` | `sha256:78a9ec72…` | 0.21.3 | 2026-11-16 |
| [`climb-v0.7.32`](../platform/priv/releases/climb-v0.7.32/) | `regents-cli` 1.10.31 | `2e8b98c` (regents-cli tag `v1.10.31`) | `68c59f9` (`plugin/`) | `2e8b98c` | `sha256:78a9ec72…` | 0.21.3 | 2026-11-17 |
| [`climb-v0.7.33`](../platform/priv/releases/climb-v0.7.33/) | `regents-cli` 1.10.32 | `a972d34` (regents-cli tag `v1.10.32`) | `803035c` (`plugin/`) | `a972d34` | `sha256:78a9ec72…` | 0.21.3 | 2026-11-17 |
| [`climb-v0.7.34`](../platform/priv/releases/climb-v0.7.34/) | `regents-cli` 1.10.33 | `c12d856` (regents-cli tag `v1.10.33`) | `67b3068` (`plugin/`) | `c12d856` | `sha256:78a9ec72…` | 0.21.3 | 2026-11-19 |

The evaluated subject is Hermes 0.19.0 up to `climb-v0.3.0`, Hermes v2026.7.20 from
`climb-v0.3.1`, and Hermes v2026.9.24 with GPT-6 Luna at high reasoning from
`climb-v0.5.0`, and each record names the Hello World Climb (`hello-world-climb@1`)
as its introduction. From `climb-v0.4.0` a record also names the starter Skill of
every Climb it publishes. The full 40-character revisions and digests are in the
records themselves.

Host Hermes is the minimum Hermes version each published record accepts, and that
published value is the one that applies.

The unified site at `https://regents.sh/techtree` serves the active bootstrap contract at [`/api/v1/techtree/bootstrap`](https://regents.sh/api/v1/techtree/bootstrap) and live capabilities at [`/api/v1/techtree/capabilities`](https://regents.sh/api/v1/techtree/capabilities).

The [changelog](https://regents.sh/techtree/changelog) lists every live release update.

## Roadmap

| Stage | User outcome |
| --- | --- |
| **Unified `regents.sh/techtree` + `regents-cli 2.0.2`** (live) | Zero-plugin discovery & calls across all `41` live Techtree MCP tools (`/mcp/techtree`), call-less multi-rail `$1` Skill Uplift (`Base x402 v2`, `Tempo MPP`, `Circle Arc`), live PubSub `AdoptionCard`, Flycast `6PN` Fileverse dDocs, `techtree_orders_trace`, Campaign 12 `Qwen4-35B-A3B` receipts (`49` total), hosted `skill-uplifts/`, Yukon `mlx.fast` fleet loops, and `8/8` golden-path Everystate proofs. |
| **0.3.0: local Skill environments** (live in `regents-cli[techtree]`) | Inspect a supported Skill locally without running it; review and approve a plan; build and check tasks offline; accept a frozen collection; run, verify, and export. |
| **Next** (in progress) | Deeper Model Factory integration, broader Yukon / Keyfleet competitive benchmark packs, and expanded Cloak (`0.9.3 Beta`) local runner integrations. |

Earlier standalone plans and handoffs (for example [`plan/v0.2.md`](plan/v0.2.md), [`plan/v0.3.0-skill-environments.md`](plan/v0.3.0-skill-environments.md), and [HANDOFF.md](../HANDOFF.md)) are kept as historical records.
