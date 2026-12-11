#!/usr/bin/env python3
"""Compare my Colab re-run of the durability benchmark with the author's published records.

usage: python3 -I durability_compare.py PUBLISHED_RESULTS_JSONL MY_RESULTS_JSONL [MY_BYTES_JSONL] --json OUT

Counts (rows, fsyncs, bytes, storage, compactions) do not depend on the machine, so they should agree closely.
Timings depend on the machine and its disk, so only the order of the harnesses and the size of the gaps are compared.
"""
import argparse
import collections
import json
import statistics

TURNS = (1, 100, 1000, 6400)
COUNT_TOLERANCE = 0.05  # counts within 5% are called a match


def load(path):
    rows = []
    for line in open(path, errors="replace"):
        line = line.strip()
        if line.startswith("{"):
            rows.append(json.loads(line))
    return rows


def med(rows, arm, mode, n, key):
    vals = [r[key] for r in rows
            if r.get("arm") == arm and r.get("mode") == mode and r.get("turns") == n and not r.get("dnf")
            and r.get(key) is not None]
    return statistics.median(vals) if vals else None


def first(rows, arm, mode, n, key):
    """Counts come from repeat 1, as the author's scoreboard takes them."""
    cells = sorted((r for r in rows if r.get("arm") == arm and r.get("mode") == mode and r.get("turns") == n
                    and not r.get("dnf") and r.get(key) is not None), key=lambda r: r.get("repeat", 1))
    return cells[0][key] if cells else None


def per_turn(v, n):
    return None if v is None else v / n


def verdict(a, b):
    if a is None or b is None:
        return "no data"
    if a == b:
        return "match"
    if max(abs(a), abs(b)) < 1e-9:
        return "match"
    return "match" if abs(a - b) / max(abs(a), abs(b)) <= COUNT_TOLERANCE else "differs"


def fmt(v, digits=2):
    if v is None:
        return "-"
    if abs(v) >= 1000:
        return "{:,.0f}".format(v)
    return ("%." + str(digits) + "f") % v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("published")
    ap.add_argument("mine")
    ap.add_argument("bytes", nargs="?")
    ap.add_argument("--json", required=True)
    o = ap.parse_args()
    pub, mine = load(o.published), load(o.mine)
    my_bytes = {(r["arm"], r["turns"]): r for r in load(o.bytes)} if o.bytes else {}
    arms = sorted({r["arm"] for r in mine if not r.get("dnf")},
                  key=lambda a: ({"strict": 0, "process": 1, "none": 2}.get(
                      next(r["guarantee"] for r in mine if r["arm"] == a), 3), a))
    guar = {a: next(r["guarantee"] for r in mine if r["arm"] == a) for a in arms}
    out = {"host_mine": next((r.get("host") for r in mine if r.get("host")), None),
           "host_published": next((r.get("host") for r in pub if r.get("host")), None),
           "versions_mine": sorted({(r.get("harness"), r.get("version")) for r in mine if r.get("version")}),
           "dnf_mine": sorted({(r["arm"], r["mode"], r["turns"], r.get("reason")) for r in mine if r.get("dnf")}),
           "counts": [], "timings": [], "gaps": []}

    print("## Counts per turn (published | mine | verdict)\n")
    tally = collections.Counter()
    for n in TURNS:
        if not any(r.get("turns") == n for r in mine):
            continue
        print("\n### %s turns\n" % format(n, ","))
        print("| arm | guarantee | rows | fsyncs | storage after close (bytes) | compactions | bytes written, author's tracer | bytes written, my strace count |")
        print("|---|---|---|---|---|---|---|---|")
        for a in arms:
            cells = []
            for label, mode, key, scale in (("rows", "run", "rows_written", n), ("fsyncs", "fsync", "fsyncs", n),
                                            ("storage", "run", "disk_bytes_after_close", n),
                                            ("compactions", "run", "compactions", 1),
                                            ("log bytes", "run", "log_write_bytes", n)):
                p, m = first(pub, a, mode, n, key), first(mine, a, mode, n, key)
                p, m = (None if p is None else p / scale), (None if m is None else m / scale)
                v = verdict(p, m)
                if v != "no data":
                    tally[v] += 1
                out["counts"].append({"arm": a, "turns": n, "measure": label, "published": p, "mine": m, "verdict": v})
                cells.append("%s | %s | %s" % (fmt(p), fmt(m), v))
            b = my_bytes.get((a, n))
            mb = b.get("strace_bytes_per_turn") if b else None
            p = per_turn(first(pub, a, "run", n, "log_write_bytes"), n)
            v = verdict(p, mb)
            if b:
                out["counts"].append({"arm": a, "turns": n, "measure": "log bytes (my strace)", "published": p,
                                      "mine": mb, "verdict": v})
                if v != "no data":
                    tally["strace " + v] += 1
            print("| %s | %s | %s | %s |" % (a, guar[a], " | ".join(cells), "%s | %s | %s" % (fmt(p), fmt(mb), v) if b else "-"))
    # The work each harness did and what it asked the system to write, as each driver reports it about itself.
    print("\n## Work done per turn, as each driver reports it (published | mine | verdict)\n")
    for n in TURNS:
        if not any(r.get("turns") == n for r in mine):
            continue
        print("\n### %s turns\n" % format(n, ","))
        print("| arm | model requests | tool calls | bytes sent to the model | raw content bytes | bytes passed to write calls (wchar) |")
        print("|---|---|---|---|---|---|")
        for a in arms:
            cells = []
            for label, key in (("model requests", "model_requests"), ("tool calls", "tool_calls"),
                               ("request bytes", "request_body_bytes"), ("raw content", "raw_payload_bytes"),
                               ("wchar", "wchar")):
                p, m = per_turn(first(pub, a, "run", n, key), n), per_turn(first(mine, a, "run", n, key), n)
                v = verdict(p, m)
                if v != "no data":
                    tally["shape " + v] += 1
                out["counts"].append({"arm": a, "turns": n, "measure": label, "published": p, "mine": m, "verdict": v})
                cells.append("%s | %s | %s" % (fmt(p), fmt(m), v))
            print("| %s | %s |" % (a, " | ".join(cells)))
    out["count_tally"] = dict(tally)
    print("\nCount tally:", dict(tally))

    print("\n## Timings (ms per turn, median of repeats): published reference machine | my Colab machine\n")
    for n in TURNS:
        if not any(r.get("turns") == n for r in mine):
            continue
        print("\n### %s turns\n" % format(n, ","))
        print("| arm | guarantee | turn ms published | turn ms mine | restart ms published (cold) | restart ms mine (caches not cleared) |")
        print("|---|---|---|---|---|---|")
        for a in arms:
            pt, mt = med(pub, a, "run", n, "turn_ms_mean"), med(mine, a, "run", n, "turn_ms_mean")
            pr, mr = med(pub, a, "resume", n, "resume_ms"), med(mine, a, "resume", n, "resume_ms")
            out["timings"].append({"arm": a, "turns": n, "turn_ms_published": pt, "turn_ms_mine": mt,
                                   "resume_ms_published": pr, "resume_ms_mine": mr})
            print("| %s | %s | %s | %s | %s | %s |" % (a, guar[a], fmt(pt, 3), fmt(mt, 3), fmt(pr), fmt(mr)))

    print("\n## Gaps: how many times slower than Nanocode in the same guarantee class (turn ms)\n")
    print("| turns | class | rival | published | mine | same winner |")
    print("|---|---|---|---|---|---|")
    nc = {"strict": "nc-gatelog-sqlite-strict", "process": "nc-gatelog-sqlite-process", "none": "nc-mem"}
    for n in TURNS:
        for a in arms:
            base = nc.get(guar[a])
            if a.startswith("nc-") or base not in arms:
                continue
            pa, pb = med(pub, a, "run", n, "turn_ms_mean"), med(pub, base, "run", n, "turn_ms_mean")
            ma, mb = med(mine, a, "run", n, "turn_ms_mean"), med(mine, base, "run", n, "turn_ms_mean")
            if None in (pa, pb, ma, mb):
                continue
            same = (pa > pb) == (ma > mb)
            out["gaps"].append({"turns": n, "class": guar[a], "rival": a, "published_ratio": pa / pb,
                                "mine_ratio": ma / mb, "same_winner": same})
            print("| %s | %s | %s | %sx | %sx | %s |" % (format(n, ","), guar[a], a, fmt(pa / pb), fmt(ma / mb),
                                                         "yes" if same else "NO"))

    # Cost of one fsync on each machine, from strict arms: (strict turn ms - process turn ms) / fsyncs per turn.
    print("\n## Cost of one fsync, estimated from each strict/process pair (ms)\n")
    for label, rows in (("published", pub), ("mine", mine)):
        for strict, process in (("nc-gatelog-sqlite-strict", "nc-gatelog-sqlite-process"),
                                ("pi-sqlite-strict", "pi-sqlite-process"), ("pi-jsonl-strict", "pi-jsonl-process")):
            for n in (1000,):
                s, p = med(rows, strict, "run", n, "turn_ms_mean"), med(rows, process, "run", n, "turn_ms_mean")
                fs, fp = first(rows, strict, "fsync", n, "fsyncs"), first(rows, process, "fsync", n, "fsyncs")
                if None in (s, p, fs) or fs == (fp or 0):
                    continue
                cost = (s - p) / ((fs - (fp or 0)) / n)
                out.setdefault("fsync_cost_ms", []).append({"set": label, "pair": strict, "turns": n, "ms": cost})
                print("- %s, %s at %s turns: %.3f ms per fsync" % (label, strict, format(n, ","), cost))
    json.dump(out, open(o.json, "w"), indent=1, default=str)


if __name__ == "__main__":
    main()
