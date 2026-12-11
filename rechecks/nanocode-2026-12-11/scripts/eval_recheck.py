#!/usr/bin/env python3
"""Independent re-derivation of the Nanocode 1.0 Terminal-Bench 4.1 CPU table.

Reads only the published records under <repo>/data. Shares no code with the
author's verify.py. Standard library only.

Usage: python3 -I eval_recheck.py <path to nanocode-eval-results> [--json OUT]
"""

from __future__ import annotations

import collections
import datetime as dt
import json
import pathlib
import random
import statistics
import sys

RESAMPLES = 20_000
SEED = 20261211

NANO = {
    "nanocode-astra": (["3ae21058-nanocode-gpt-6.2-astra"], "nc-codex-astra", "gpt-6.2-astra"),
    "nanocode-sol": (["731a3429-nanocode-gpt-6.2-sol"], "nc-codex-sol", "gpt-6.2-sol"),
    "nanocode-opus": (["07d0ed92-nanocode-claude-opus-5.5"], "nc-claude-opus", "claude-opus-5-5"),
}
PI_RUNS = [
    "1cb0d57b-pi-1.8-gpt-6.2-r1",
    "67eeb7de-pi-1.8-gpt-6.2-r2",
    "050d1281-pi-1.8-gpt-6.2-r3",
    "5641c7c4-pi-1.8-gpt-6.2-r4",
    "1d584e30-pi-1.8-gpt-6.2-r5",
    "2c228d21-pi-1.8-gpt-6.2-r6",
]
PI = {"pi-astra": ("pi-astra", "gpt-6.2-astra"), "pi-sol": ("pi-sol", "gpt-6.2-sol")}
HARBOR = {
    "codex-astra": "codex-gpt-6.2-astra",
    "codex-sol": "codex-gpt-6.2-sol",
    "claudecode-opus": "claude-code-opus-5.5",
    "claudecode-fable": "claude-code-fable-5.2",
    "claudecode-sonnet": "claude-code-sonnet-5.5",
}
PUBLISHED = {
    "nanocode-astra": (212, 6.90),
    "pi-astra": (212, 6.09),
    "codex-astra": (194, 6.87),
    "nanocode-sol": (200, 1.66),
    "pi-sol": (196, 1.82),
    "codex-sol": (195, 1.72),
    "nanocode-opus": (211, 19.80),
    "claudecode-opus": (202, 21.74),
    "claudecode-fable": (199, 76.00),
    "claudecode-sonnet": (194, 34.76),
}
COMPARISONS = [
    ("nanocode-astra", "pi-astra"),
    ("nanocode-astra", "codex-astra"),
    ("nanocode-sol", "pi-sol"),
    ("nanocode-sol", "codex-sol"),
    ("nanocode-opus", "claudecode-opus"),
    ("nanocode-opus", "claudecode-fable"),
    ("nanocode-astra", "claudecode-fable"),
]


def jsonl(path: pathlib.Path) -> list[dict]:
    return [json.loads(line) for line in path.open(encoding="utf-8") if line.strip()]


def token_cost(rows: list[dict], rate: dict) -> float:
    total = 0.0
    for row in rows:
        usage = row.get("usage") or {}
        cached = usage.get("cached_tokens", 0)
        total += (usage.get("input_tokens", 0) - cached) * rate["uncached_input_usd"]
        total += cached * rate["cached_input_usd"]
        total += usage.get("output_tokens", 0) * rate["output_usd"]
    return total / 1e6


def exec_seconds(row: dict) -> float | None:
    span = (row.get("timing_ms") or {}).get("agentExecution")
    if not span:
        return None
    return (span["finishedAt"] - span["startedAt"]) / 1000.0


def wall_seconds(row: dict) -> float | None:
    if row.get("started_at_ms") is None or row.get("finished_at_ms") is None:
        return None
    return (row["finished_at_ms"] - row["started_at_ms"]) / 1000.0


def iso_seconds(start: str | None, end: str | None) -> float | None:
    if not start or not end:
        return None
    return (dt.datetime.fromisoformat(end) - dt.datetime.fromisoformat(start)).total_seconds()


def quantiles(values: list[float]) -> dict:
    if not values:
        return {"n": 0}
    ordered = sorted(values)
    pick = lambda q: ordered[min(len(ordered) - 1, int(q * len(ordered)))]
    return {
        "n": len(ordered),
        "median_min": round(pick(0.5) / 60, 1),
        "p90_min": round(pick(0.9) / 60, 1),
        "max_min": round(ordered[-1] / 60, 1),
    }


def cluster_bootstrap(per_task_a: dict[str, int], per_task_b: dict[str, int] | None, rng: random.Random) -> dict:
    tasks = sorted(per_task_a)
    values = [
        (per_task_a[t] - (per_task_b[t] if per_task_b else 0)) / 5.0 for t in tasks
    ]
    n = len(values)
    point = 100.0 * sum(values) / n
    draws = []
    for _ in range(RESAMPLES):
        draws.append(100.0 * sum(values[rng.randrange(n)] for _ in range(n)) / n)
    draws.sort()
    out = {
        "point_pct": round(point, 2),
        "ci95_low": round(draws[int(0.025 * RESAMPLES)], 2),
        "ci95_high": round(draws[int(0.975 * RESAMPLES) - 1], 2),
    }
    if per_task_b is not None:
        # paired sign-flip permutation test over tasks, two-sided
        observed = abs(sum(values))
        hits = 0
        for _ in range(RESAMPLES):
            if abs(sum(v if rng.random() < 0.5 else -v for v in values)) >= observed - 1e-12:
                hits += 1
        out["sign_flip_p"] = round(hits / RESAMPLES, 4)
        out["tasks_a_better"] = sum(1 for v in values if v > 0)
        out["tasks_b_better"] = sum(1 for v in values if v < 0)
        out["tasks_tied"] = sum(1 for v in values if v == 0)
    return out


def main() -> int:
    repo = pathlib.Path(sys.argv[1]).resolve()
    data = repo / "data"
    tasks_doc = json.load((data / "tasks.json").open())
    pricing = json.load((data / "pricing.json").open())["models"]
    cpu = {item["task"]: item for item in tasks_doc["cpu_tasks"]}
    checksum_key = next(k for k in next(iter(cpu.values())) if "checksum" in k or "sha" in k)
    report: dict = {"repo_commit_checked": None, "pairs": {}, "findings": {}}

    per_task: dict[str, dict[str, int]] = {}
    resolved_rows: dict[str, list[dict]] = {}
    checksums: dict[str, set[str]] = collections.defaultdict(set)
    for task, item in cpu.items():
        checksums[task].add(item[checksum_key])

    # --- Nanocode single runs
    run_meta = {}
    for pair, (runs, agent, model) in NANO.items():
        run_dir = data / "nanoeval" / "runs" / runs[0]
        meta = json.load((run_dir / "run.json").open())
        run_meta[pair] = meta
        rows = [r for r in jsonl(run_dir / "attempts.jsonl") if r["agent_id"] == agent]
        resolved_rows[pair] = rows

    # --- Pi stitched: rebuild slot histories in run order
    pi_all: dict[str, list[dict]] = {p: [] for p in PI}
    pi_meta = {}
    for run in PI_RUNS:
        run_dir = data / "nanoeval" / "runs" / run
        pi_meta[run] = json.load((run_dir / "run.json").open())
        for row in jsonl(run_dir / "attempts.jsonl"):
            for pair, (agent, _model) in PI.items():
                if row["agent_id"] == agent:
                    pi_all[pair].append({**row, "_run": run[:8]})
    stitch_audit = {}
    for pair, rows in pi_all.items():
        slots: dict[tuple[str, int], list[dict]] = collections.defaultdict(list)
        for row in rows:
            slots[(row["task"], int(row["repeat"]))].append(row)
        chosen = []
        multi_settled = []
        first_attempt = collections.Counter()
        first_run_only = collections.Counter()
        attempts_per_slot = collections.Counter()
        for key, history in sorted(slots.items()):
            settled = [h for h in history if h["outcome"] in ("passed", "failed")]
            chosen.append(settled[-1] if settled else history[-1])
            attempts_per_slot[len(history)] += 1
            first_attempt[history[0]["outcome"]] += 1
            run1 = [h for h in history if h["_run"] == "1cb0d57b"]
            first_run_only[run1[0]["outcome"] if run1 else "absent"] += 1
            if len(settled) > 1:
                multi_settled.append((key, [(h["_run"], h["outcome"]) for h in history]))
        resolved_rows[pair] = chosen
        # the earliest settled attempt per slot, as an alternative selection rule
        earliest = []
        for key, history in sorted(slots.items()):
            settled = [h for h in history if h["outcome"] in ("passed", "failed")]
            earliest.append(settled[0] if settled else history[-1])
        errored_with_tokens = [
            r for r in rows if r["outcome"] == "errored" and (r.get("usage") or {}).get("model_calls", 0) > 0
        ]
        error_kinds = collections.Counter(
            ((r.get("failure") or {}).get("kind"), ((r.get("failure") or {}).get("message") or "")[:70])
            for r in rows
            if r["outcome"] == "errored"
        )
        stitch_audit[pair] = {
            "raw_attempts": len(rows),
            "slots": len(slots),
            "attempts_per_slot": dict(sorted(attempts_per_slot.items())),
            "slots_with_more_than_one_settled_attempt": len(multi_settled),
            "multi_settled_examples": multi_settled[:10],
            "first_attempt_outcomes": dict(first_attempt),
            "run1_only_outcomes": dict(first_run_only),
            "passed_if_earliest_settled_chosen": sum(1 for r in earliest if r["outcome"] == "passed"),
            "errored_attempts_that_made_model_calls": len(errored_with_tokens),
            "errored_attempts_with_model_calls_median_calls": (
                statistics.median((r["usage"]["model_calls"]) for r in errored_with_tokens)
                if errored_with_tokens
                else None
            ),
            "error_kinds_top": [(k, v) for k, v in error_kinds.most_common(6)],
        }
    report["findings"]["pi_stitching"] = stitch_audit

    # --- Harbor rows
    harbor_meta = {}
    harbor_all = {}
    for pair, folder in HARBOR.items():
        hdir = data / "harbor" / folder
        harbor_meta[pair] = json.load((hdir / "row.json").open())
        trials = jsonl(hdir / "trials.jsonl")
        harbor_all[pair] = trials
        resolved_rows[pair] = [t for t in trials if t["cpu_subset"]]

    # --- Recount every pair
    for pair, rows in resolved_rows.items():
        seen = collections.Counter((r["task"], int(r["repeat"])) for r in rows)
        outcomes = collections.Counter(r["outcome"] for r in rows)
        counts = {t: 0 for t in cpu}
        for r in rows:
            checksums[r["task"]].add(r["task_checksum"])
            if r["outcome"] == "passed":
                counts[r["task"]] += 1
        per_task[pair] = counts
        repeats_ok = all(
            sorted(rep for (t, rep) in seen if t == task) == [1, 2, 3, 4, 5] for task in cpu
        )
        report["pairs"][pair] = {
            "trials": len(rows),
            "unique_slots": len(seen),
            "duplicate_slots": sum(1 for v in seen.values() if v > 1),
            "tasks": len({t for t, _ in seen}),
            "non_cpu_tasks": sorted({t for t, _ in seen if t not in cpu}),
            "every_task_has_repeats_1_to_5": repeats_ok,
            "outcomes": dict(outcomes),
            "passed": outcomes["passed"],
            "pass_rate_pct": round(100.0 * outcomes["passed"] / len(rows), 2),
            "published_passed": PUBLISHED[pair][0],
            "passed_matches_published": outcomes["passed"] == PUBLISHED[pair][0],
        }

    # --- Costs
    costs = {}
    for pair, (runs, agent, model) in NANO.items():
        rows = resolved_rows[pair]
        passed = report["pairs"][pair]["passed"]
        metered = sum((r.get("usage") or {}).get("metered_cost_usd") or 0 for r in rows)
        list_cost = token_cost(rows, pricing[model])
        spend = run_meta[pair]["spend"]
        costs[pair] = {
            "token_list_usd": round(list_cost, 2),
            "token_list_per_pass": round(list_cost / passed, 2),
            "sum_of_per_attempt_metered_usd": round(metered, 2),
            "run_level_metered_usd": round(spend["model_usd"], 2),
            "run_level_per_pass": round(spend["model_usd"] / passed, 2),
            "run_unpriced_responses": spend.get("unpriced_responses"),
            "run_listed_responses": spend.get("listed_responses"),
            "run_uncosted_attempts": spend.get("uncosted_attempts"),
            "attempts_without_usage": sum(1 for r in rows if not r.get("usage")),
            "cache_write_tokens": sum((r.get("usage") or {}).get("cache_write_tokens", 0) for r in rows),
            "published_per_pass": PUBLISHED[pair][1],
            "run_state": run_meta[pair].get("state"),
            "provider": run_meta[pair]["agents"][0].get("provider"),
        }
    for pair, (agent, model) in PI.items():
        rows = resolved_rows[pair]
        passed = report["pairs"][pair]["passed"]
        stitched = token_cost(rows, pricing[model])
        everything = token_cost(pi_all[pair], pricing[model])
        costs[pair] = {
            "token_list_usd_stitched_310": round(stitched, 2),
            "per_pass_stitched": round(stitched / passed, 2),
            "token_list_usd_all_attempts": round(everything, 2),
            "per_pass_all_attempts": round(everything / passed, 2),
            "published_per_pass": PUBLISHED[pair][1],
        }
    for pair in HARBOR:
        hm = harbor_meta[pair]["harbor_66_task_metrics"]
        passed62 = report["pairs"][pair]["passed"]
        costs[pair] = {
            "harbor_total_cost_usd_66_tasks": hm["total_cost_usd"],
            "harbor_successes_66_tasks": hm["successes"],
            "per_pass_66_over_66": round(hm["total_cost_usd"] / hm["successes"], 2),
            "per_pass_if_66_task_cost_over_62_task_passes": round(hm["total_cost_usd"] / passed62, 2),
            "published_per_pass": PUBLISHED[pair][1],
            "token_fields": {
                k: hm.get(k)
                for k in ("total_tokens", "uncached_input_tokens", "cached_input_tokens", "output_tokens")
            },
            "uncached_plus_output_equals_total": hm.get("uncached_input_tokens", 0) + hm.get("output_tokens", 0)
            == hm.get("total_tokens"),
            "cached_exceeds_what_uncached_label_allows": hm.get("cached_input_tokens", 0)
            > hm.get("total_tokens", 0) - hm.get("uncached_input_tokens", 0) - hm.get("output_tokens", 0),
        }
    report["findings"]["costs"] = costs

    # --- Task checksums
    mismatched = {t: sorted(v) for t, v in checksums.items() if len(v) != 1}
    report["findings"]["task_checksums"] = {
        "tasks_checked": len(checksums),
        "tasks_with_more_than_one_checksum_across_sources": len(mismatched),
        "examples": dict(list(mismatched.items())[:5]),
    }

    # --- Time limits and durations
    durations = {}
    harbor_cap: dict[str, float] = collections.defaultdict(float)
    for pair in HARBOR:
        spans = []
        for t in resolved_rows[pair]:
            sec = iso_seconds(t["agent_execution_started_at"], t["agent_execution_finished_at"])
            if sec is not None:
                spans.append(sec)
                harbor_cap[t["task"]] = max(harbor_cap[t["task"]], sec)
        whole = [iso_seconds(t["started_at"], t["finished_at"]) for t in resolved_rows[pair]]
        durations[pair] = {
            "agent_execution": quantiles(spans),
            "whole_trial": quantiles([w for w in whole if w is not None]),
            "trials_without_agent_execution_times": sum(
                1 for t in resolved_rows[pair] if not t["agent_execution_started_at"]
            ),
            "trial_dates": [
                min(t["started_at"] for t in resolved_rows[pair])[:10],
                max(t["started_at"] for t in resolved_rows[pair])[:10],
            ],
            "row_date": harbor_meta[pair]["date"],
            "avg_trial_duration_sec_published_66": harbor_meta[pair]["harbor_66_task_metrics"].get(
                "avg_trial_duration_sec"
            ),
            "exceptions_in_cpu_trials": dict(
                collections.Counter(str(t["exception_type"]) for t in resolved_rows[pair] if t["exception_type"])
            ),
        }
    for pair in list(NANO) + list(PI):
        rows = resolved_rows[pair]
        execs = [(r, exec_seconds(r)) for r in rows]
        walls = [(r, wall_seconds(r)) for r in rows]
        over = [
            (r, s)
            for r, s in walls
            if s is not None and harbor_cap.get(r["task"]) and s > harbor_cap[r["task"]]
        ]
        durations[pair] = {
            "agent_execution_field": quantiles([s for _, s in execs if s is not None]),
            "attempts_where_agent_execution_field_is_zero": sum(1 for _, s in execs if s == 0),
            "started_to_finished": quantiles([s for _, s in walls if s is not None]),
            "attempts_longer_than_longest_harbor_agent_run_on_same_task": len(over),
            "of_those_passed": sum(1 for r, _ in over if r["outcome"] == "passed"),
            "passes_over_1h": sum(1 for r, s in walls if s and s > 3600 and r["outcome"] == "passed"),
            "passes_over_2h": sum(1 for r, s in walls if s and s > 7200 and r["outcome"] == "passed"),
            "passes_over_4h": sum(1 for r, s in walls if s and s > 14400 and r["outcome"] == "passed"),
        }
    report["findings"]["durations"] = durations
    report["findings"]["run_limits"] = {
        pair: {
            "limits": run_meta[pair]["limits"],
            "web_blocklist_entries": None
            if run_meta[pair].get("web_blocklist") is None
            else len(run_meta[pair]["web_blocklist"]),
            "state": run_meta[pair]["state"],
            "pins": run_meta[pair].get("nanocode_pins"),
        }
        for pair in NANO
    }
    report["findings"]["pi_run_limits"] = {
        run[:8]: {
            "limits": meta["limits"],
            "web_blocklist": meta.get("web_blocklist"),
            "pins": meta.get("nanocode_pins"),
            "counts": meta.get("counts"),
        }
        for run, meta in pi_meta.items()
    }

    # --- Nanocode errored attempts
    report["findings"]["nanocode_errored"] = {
        pair: [
            {
                "task": r["task"],
                "repeat": r["repeat"],
                "claims": r.get("claims"),
                "kind": (r.get("failure") or {}).get("kind"),
                "message": ((r.get("failure") or {}).get("message") or "")[:140],
            }
            for r in resolved_rows[pair]
            if r["outcome"] == "errored"
        ]
        for pair in NANO
    }
    report["findings"]["nanocode_failed_with_failure_note"] = {
        pair: collections.Counter(
            ((r.get("failure") or {}).get("kind"), ((r.get("failure") or {}).get("message") or "")[:90])
            for r in resolved_rows[pair]
            if r["outcome"] == "failed" and r.get("failure")
        ).most_common(8)
        for pair in NANO
    }
    report["findings"]["nanocode_claims"] = {
        pair: dict(collections.Counter(r.get("claims") for r in resolved_rows[pair])) for pair in NANO
    }

    # --- Uncertainty
    rng = random.Random(SEED)
    report["findings"]["pass_rate_ci"] = {
        pair: cluster_bootstrap(per_task[pair], None, rng) for pair in PUBLISHED
    }
    report["findings"]["paired_differences"] = {
        f"{a} minus {b}": cluster_bootstrap(per_task[a], per_task[b], rng) for a, b in COMPARISONS
    }

    out = json.dumps(report, indent=2, default=str)
    if len(sys.argv) > 3 and sys.argv[2] == "--json":
        pathlib.Path(sys.argv[3]).write_text(out + "\n", encoding="utf-8")
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
