# Nanocode re-check

Independent re-check of the published Nanocode results, 11 December 2026, by Regents Labs (Techtree).

The work was done by an AI agent (Claude) working for Regents Labs, by hand. It is not an Uplift Factory order, and no person has repeated it yet. Every script and raw output is in this folder so that anyone can.

Summary card: https://regents.sh/techtree/results?open=nanocode-recheck-2026-12-11#experiment-nanocode-recheck-2026-12-11

Corrections are welcome: open an issue on this repository.

Sources, as published on that date:

- Eval records: `github.com/nanocodexyz/nanocode-eval-results` at commit `a3f1ee3`
- Durability benchmark: `github.com/nanocodexyz/nanocode-durability-bench` at commit `92bc5dd`

## Verdict

The published numbers are honest arithmetic. Every count, cost and scoreboard cell that can be re-derived from the
published records re-derives exactly. A fresh run of the durability benchmark for Nanocode, Allen and Pi on two
different machines reproduced every count that could be compared to within 1% (108 of 108, and 14 of 14 for bytes
written) and the same winner in every comparison that carries a durability guarantee. The kill-and-recover tests behaved the same way
on the Nanocode version named in the scoreboard as in the author's older results.

The claims made from those numbers need to be narrower than the headline figures suggest:

- **Eval.** Nanocode ties Pi and is ahead of Codex and Claude Code by 2 to 6 points on 310 trials. None of those leads
  is statistically clear. "Matches the best harnesses" is supported; "beats them" is not yet.
- **Durability.** Nanocode is clearly the lightest and fastest store on the benchmark's main workload. Most of that comes
  from saving once per turn where the others save at every step, which is a trade and not a free win, and the main
  workload repeats the same content every turn, which flatters compression. On the heavier workload with unique
  content the lead over Pi is about 6 times in turn time and 8 times in bytes written, not the 8 times and 450 times of
  the main scoreboard, and there Pi is set to keep every tool output whole while Nanocode shortens large ones. No test
  in the benchmark cuts the power.

No eval trial was re-run. Re-running the eval needs paid model access and task sandboxes; see Scope.

## Scope

| Part | Re-derived from published records | Re-run independently |
|---|---|---|
| Eval, 10 harness and model pairs, 3,100 trials | Yes, all of it | No |
| Durability, main workload, Nanocode, Allen and Pi on SQLite and JSONL | Yes | Yes, on two cloud machines |
| Durability, kill-and-recover tests, Nanocode and Pi | Read | Yes, on one cloud machine |
| Durability, heavier workload with unique content, Nanocode and Pi | Read | Partly: Pi stops at turn 10 as configured |
| Durability, Postgres, Cloudflare and Vercel arms, Claude Code, Codex, fx, omp | Yes | No |
| Durability, power loss | Not tested by the benchmark | No |

## Eval

### Confirmed

- The author's own checker reports no errors on any of the 10 pairs.
- Our own recount from the raw records, written without reading the author's checker, gives the same solved counts for all
  10 pairs. Each pair has exactly 310 trials (62 tasks, 5 repeats), no duplicates and no missing repeats.

| Harness and model | Solved of 310 | Rate |
|---|---|---|
| Nanocode, Astra | 212 | 68.4% |
| Pi, Astra | 212 | 68.4% |
| Codex, Astra | 194 | 62.6% |
| Nanocode, Sol | 200 | 64.5% |
| Pi, Sol | 196 | 63.2% |
| Codex, Sol | 195 | 62.9% |
| Nanocode, Opus 5.5 | 211 | 68.1% |
| Claude Code, Opus 5.5 | 202 | 65.2% |
| Claude Code, Fable 5.2 | 199 | 64.2% |
| Claude Code, Sonnet 5.5 | 194 | 62.6% |

- The cost figures reproduce from the token records and the price list.
- Time limits are fair. Every one of the 62 tasks has an official limit of 8 hours. The Nanocode and Pi runs had the
  deadline switched off, but no attempt ran past 8 hours.
- The Pi rows are stitched from several runs. The stitching is clean: no slot had a failure replaced by a later pass,
  and taking the earliest settled attempt instead of the latest gives the same totals.
- The five rival rows match the live public leaderboard exactly: trials, passes, cost, tokens and dates.
- 61 of the 62 tasks are the same version in every source. One trial of one rival ran a different version of one task.

### Caveats

1. **The leads are inside the noise.** With tasks resampled as groups, each rate has a 95% range of about 10 points
   either side. Paired by task:

   | Comparison | Lead, points | 95% range | Chance it is noise (p) |
   |---|---|---|---|
   | Nanocode vs Pi, Astra | 0.0 | -3.6 to +3.9 | 1.00 |
   | Nanocode vs Codex, Astra | +5.8 | 0.0 to +12.3 | 0.08 |
   | Nanocode vs Pi, Sol | +1.3 | -4.8 to +7.1 | 0.76 |
   | Nanocode vs Codex, Sol | +1.6 | -3.6 to +7.4 | 0.66 |
   | Nanocode vs Claude Code, Opus 5.5 | +2.9 | -2.6 to +8.7 | 0.38 |
   | Nanocode Opus 5.5 vs Claude Code Fable 5.2 | +3.9 | -2.6 to +11.0 | 0.32 |

   The largest lead comes from 9 tasks better, 4 worse and 49 tied.
2. **Nobody outside has run a trial.** The records are the author's own exports. No transcripts are published, so what
   each agent did on a task cannot be inspected. The rivals' per-trial records could not be confirmed against the public
   leaderboard, only their totals.
3. **The rows were not run under the same conditions.**
   - The list of blocked websites that stops an agent looking up answers was on for the two Nanocode runs on Astra and
     Sol, off for the Nanocode run on Opus 5.5 and for every Pi run, and is unknown for the rivals.
   - The Nanocode build differs between rows.
   - The rival rows were run by other parties between September and November on older harness versions; the Nanocode and
     Pi rows were run on the author's own infrastructure on 4 to 8 December.
4. **The Nanocode run on Opus 5.5 was still running when exported.** Five trials had not finished. They count as
   failures, which is the cautious direction.
5. **Retries were uneven.** On Pi's first run 261 of 310 slots (Astra) and 264 (Sol) hit infrastructure errors and were
   retried on later builds of the test infrastructure. Nanocode's errored slots (4 on Astra, 1 on Sol) were not retried
   and count as failures. That favours Pi slightly, not Nanocode.
6. **Cost per pass is a list-price estimate for two rows.** For Nanocode on Astra and Sol the published cost ($1,463
   and $332) is tokens multiplied by list price. The runs' own metered spend was $361 and $131, with almost every
   response recorded as unpriced. The estimate is the right basis for comparing harnesses, but it should be labelled as
   an estimate. The Opus 5.5 row has 551 unpriced responses and 11 attempts with no cost, so it is slightly understated.
   The rivals' cost per pass divides the cost of all 66 tasks by passes on all 66; the author states this.
7. **"CPU subset" needs one more sentence.** Four tasks are left out. Three need a large GPU. The fourth,
   `medical-claims-processing`, needs none, so its exclusion needs a stated reason.
8. **Two rival rows carry no run times.** The per-trial records for Claude Code on Opus 5.5 and Sonnet 5.5 have no
   agent run time for nearly every trial and look like re-scored records, so speed cannot be compared for them.
9. **The leaderboard's top entry is not in the table.** On 11 December the public board for the same benchmark is led
   by GitHub Copilot at 71.2% on all 66 tasks. It uses a different task count and model, so it is not directly
   comparable, but a reader will look for it.
10. One field in the rival records is mislabelled: `uncached_input_tokens` holds total input tokens.

## Durability

### Confirmed

- The published scoreboard regenerates from the cited records with the author's script, cell for cell. The headline
  tally is identical: in the strict class 14, 12, 11 and 12 columns won and none lost at 1, 100, 1,000 and 6,400
  turns; in the process class 12, 10, 9 and 9 won and one lost at 6,400.
- Our own recount of the main columns straight from the records agrees with the table.
- The rivals run at their own documented settings for each guarantee (Allen: its production defaults; Pi: full
  synchronous mode, or fsync on for its JSONL store). Pi 1.7.0, used in the scoreboard, performs the same as 1.8.0 in
  the author's other records, so the older Pi version is not a handicap.
- The CPU column mixes two ways of measuring and is marked as such; it is left out of the headline tally.
- All 50 cells that did not finish belong to other harnesses reaching their configured turn limits. None is a Nanocode
  cell and none is hidden.

Main figures at 1,000 turns, strict guarantee, reference machine:

| Harness | ms per turn | fsyncs per turn | Rows per turn | Bytes written per turn | Storage per turn |
|---|---|---|---|---|---|
| Nanocode on SQLite | 0.75 | 1.0 | 1.0 | 1,240 | 224 |
| Allen on SQLite | 1.35 | 6.2 | 16.0 | 204,572 | 6,472 |
| Pi on SQLite | 6.09 | 12.4 | 54.2 | 562,638 | 5,890 |
| Pi on JSONL | 9.68 | 30.1 | n/a | 13,217 | 5,818 |

### Caveats

1. **One save per turn is the main reason for the speed, and it is a trade.** Nanocode makes a turn durable once, at
   its end: one fsync and one row. Allen saves about 6 times a turn and Pi 12 to 30 times, once per step. The author's
   own kill tests (4 December, older versions) show what that buys and costs:

   | Kill test | Nanocode | Pi |
   |---|---|---|
   | Killed during 8 parallel reads, 5 done | re-ran all 5 finished reads | re-ran none |
   | Killed after 5 of 6 rounds | kept 3 rounds, re-ran 2 | kept all 5 |
   | Killed while an answer streamed, 26 pieces in | kept 0 | kept 17 |
   | Killed just after an outside payment was written | no duplicate, receipt reconciled | no duplicate, left unreconciled |
   | Restart time after the kill | 2 to 49 ms | 8 to 2,035 ms |

   Nanocode is best on the case that matters most for safety and on restart speed, and it redoes more finished work.
   The main scoreboard counts "fewer fsyncs" as a column won and does not show the other side. Our re-run on the
   Nanocode version named in the scoreboard showed the same behaviour in every test (see Re-run).
2. **The main workload flatters compression.** Each turn is 1,700 bytes, of which 1,500 (the tool output and the
   answer) are byte-for-byte identical in every turn. Nanocode's "writes less than the raw content" (0.73 times) rests
   on that. On the author's heavier workload with unique content (4 December, older versions) Nanocode wrote about
   0.86 times the raw content and led Pi by about 5 times in turn time and 6 times in bytes, not the 8 times and 450
   times of the main scoreboard. Our re-run on the scoreboard's versions gives about 6 times and 8 times (see Re-run).
3. **The heavier workload does not hold the two harnesses to the same rule on tool output.** The benchmark raises
   Pi's limit on tool output to 16 MiB so that Pi keeps every output whole; the author's own note of 10 December gives
   Pi's default as 52 KB. Nanocode runs at its default, which shortens large outputs: in our run 21 of the newest
   turn's 24 outputs came back byte-identical after a restart, and 85% of that turn's bytes were kept on an ordinary
   turn and 18% on a turn holding a 2.4 MiB output, against 24 of 24 and 100% for Pi. Keeping everything whole is what makes Pi write several times the raw content, and it is also why
   Pi stops at turn 10 (see caveat 7). The kill tests use the same raised limit for Pi.
4. **Nothing cuts the power.** "Strict" means a turn survives power loss. The benchmark assigns that label from
   settings and counted fsyncs. The tool for simulating power loss is an optional install and no test uses it.
5. **The published run cannot be traced to public code.** Its records name a benchmark commit that is not in the public
   history. The run folder records no date and no command (the scoreboard prints "?" for both) and is assembled from
   several partial runs. The README's "Latest" link points at an older folder.
6. **There is no Nanocode 1.0 to check.** The repository's newest tag is v0.6.7. The benchmarked version is a commit
   from 6 December; the main branch has moved 145 commits since.
7. **The heavier and kill-test results are stale, and the heavier one no longer reproduces for Pi.** They are from
   4 December, older Nanocode versions and other machines. The public benchmark's stand-in model refuses any request
   over 200,000 tokens, for every harness. With Pi set to keep every output whole, the first 2.4 MiB output (turn 10)
   goes to the model whole and is refused, on Pi 1.7.0 and on 1.8.0. The published result shows Pi completing 250
   turns with every output whole, which the current rule does not allow. The author's note of 10 December records the same stop on another
   store and shows Pi finishing all 250 turns at its default limit.
8. **Home ground.** The repository holds about 110 result sets from nine days. Nanocode was tuned against this
   benchmark run by run while the rivals ran at stock settings. That is normal development and worth saying.
9. **Only Allen and Pi are like-for-like on speed.** Claude Code and Codex talk to the mock model over a local network
   connection and start a subprocess per tool call, while Nanocode, Allen and Pi run in one process. The 30 to 60 times
   gaps against those two are not storage gaps. The author states this in the specification.
10. **The reference disk is very fast.** One fsync costs about 0.1 ms there. On slower disks every harness's strict
    mode costs more in proportion to its fsync count, which widens Nanocode's lead. Our re-run, on disks where one fsync
    costs 3 to 5 ms, shows exactly that.
11. **The public benchmark does not build at its newest commit.** At `92bc5dd` the Nanocode driver fails to compile:
    a commit of 10 December removed a function that another file still imports. The previous commit, `1965720`, builds.

## Re-run

### Setup

- Two rented cloud machines on 11 December 2026: 8 virtual CPUs, 51 GB memory, Ubuntu 24.04, kernel 6.6, network
  disk. Machine 1 has an Intel Xeon at 2.2 GHz, machine 2 an AMD EPYC 7B12.
- Everything was built from source on each machine: the benchmark at public commit `1965720` (the newest does not
  compile, see caveat 11), Nanocode `8e5adef2`, Allen `8d9ac00d` and Pi 1.7.0, the versions named in the published
  scoreboard, with rustc 1.100 and Node 24.23.0. Pi 1.8.0 was used for the kill tests, as in the author's.
- Arms run: Nanocode, Allen and Pi in memory; Nanocode, Allen and Pi on SQLite; Pi on JSONL; strict and process
  guarantees where the harness offers them. Eleven arms.

### Main

244 measurements, none failed: 1, 100 and 1,000 turns with three repeats on machine 1, and 6,400 turns with one repeat
on machine 2.

**Counts.** Every count that both data sets hold agrees to within 1%: 108 of 108 comparisons of rows, fsyncs,
storage after close and compactions per turn, 97 of them identical and the largest difference 0.6%. Bytes written were counted a second way, by tracing each harness's write calls, because the
author's tracer cannot attach on these machines; 14 of 14 agree with the published figures to within 0.5%.
A further 104 comparisons describe the workload itself (model requests, tool calls, raw content, characters
written): 103 agree to within 1%, and one differs by 5.6% (characters written by Pi on JSONL at 1 turn: 17,086
published, 18,045 re-run).

| At 1,000 turns, strict | Rows per turn | fsyncs per turn | Storage per turn | Bytes written, published | Bytes written, our count |
|---|---|---|---|---|---|
| Nanocode on SQLite | 1.01 | 1.01 | 224 | 1,240 | 1,240 |
| Allen on SQLite | 16.01 | 6.15 | 6,472 to 6,488 | 204,349 to 204,896 | 205,258 |
| Pi on SQLite | 54.16 | 12.42 | 5,890 | 562,638 | 562,638 |
| Pi on JSONL | n/a | 30.08 | 5,818 | 13,217 | 13,216 |

**Speed.** These disks are slow to confirm a save: one fsync costs 3 to 5 ms here against about 0.1 ms on the
reference machine. Every strict figure is therefore several times higher than published, and the harnesses that save
more often fall further behind.

| Milliseconds per turn | 1,000 turns, published | 1,000 turns, re-run | 6,400 turns, published | 6,400 turns, re-run |
|---|---|---|---|---|
| Nanocode, strict | 0.75 | 7.0 | 0.71 | 4.0 |
| Allen, strict | 1.35 | 34.1 | 1.46 | 25.3 |
| Pi on SQLite, strict | 6.09 | 82.0 | 6.00 | 55.0 |
| Pi on JSONL, strict | 9.68 | 180.6 | 9.41 | 119.4 |
| Nanocode, process | 0.64 | 1.7 | 0.64 | 1.3 |
| Pi on SQLite, process | 5.22 | 17.9 | 5.19 | 10.5 |
| Pi on JSONL, process | 5.56 | 29.5 | 5.28 | 16.1 |

**Order.** Nanocode is the fastest in every strict and process comparison at every length, in both data sets.

| Times slower than Nanocode, 1 to 6,400 turns | Published | Re-run |
|---|---|---|
| Allen, strict | 1.4 to 2.1 | 4.0 to 6.3 |
| Pi on SQLite, strict | 7.7 to 13.9 | 11.7 to 16.8 |
| Pi on JSONL, strict | 13 to 19 | 25.7 to 29.8 |
| Pi on SQLite, process | 8.1 to 14.4 | 8.0 to 19.0 |
| Pi on JSONL, process | 8.2 to 17.2 | 12.2 to 30.6 |

With no persistence at all, Allen in memory is faster than Nanocode in memory at 1 and 100 turns in both data sets,
and one near tie at 1 turn changed sides (Allen on a memory-backed SQLite file: 1.75 times slower published, 0.96
in the re-run).

**Scoreboard.** The author's scoreboard script, run on our records, gives: strict, 10 columns won, 1 lost and 1 tied at
1 turn, 9 won and 1 tied at 100 and at 1,000 turns, 8 won and 1 tied at 6,400; process, 9 won and 3 tied at 1 turn,
8 won and 2 tied at 100 and at 1,000, 8 won and 1 tied at 6,400. The one loss is peak memory at 1 turn (8.68 MB
against Allen's 8.15 MB). Our tables have fewer columns than the published one because the tracer column and the arms
we did not run are absent.

### Kills

Run on machine 1 with Nanocode `8e5adef2` and Pi 1.8.0; 36 rows. The author's results are from 4 December on Nanocode
`6228340`.

| Kill test | Nanocode, published | Nanocode, re-run | Pi, published | Pi, re-run |
|---|---|---|---|---|
| Killed during 8 parallel reads, 5 done: finished reads re-run | 5 of 5 | 5 of 5 | 0 of 5 | 0 of 5 |
| Killed after 5 of 6 rounds: rounds kept | 3 of 5 | 3 of 5 | 5 of 5 | 5 of 5 |
| Killed just after an outside payment: duplicates | 0 | 0 | 0 | 0 |
| Same test: receipt reconciled on restart | yes | yes | no | no |
| Killed while an answer streamed: pieces kept of 26 | 0 | 0 | 17 | 17 to 18 |
| Damaged tail of the log: clean reopen, earlier turns intact | yes | yes | yes | yes |
| Restart time after the round-chain kill, ms | 21 | 88 | 2,035 | 2,225 |

The behaviour is the same in every test. One figure moved: on the matched cost test Nanocode wrote 146 KB per turn
against 49 KB in the published results, while Pi's figure is unchanged (3.73 MB against 3.72 MB). The author's own
results of 6 December on another Nanocode build (`57037b7`) show 152 KB, so this is a change between Nanocode
versions and not an effect of the machine. On the version in the scoreboard Pi writes about 26 times what Nanocode
does on that test, not 77 times.

### Heavy

The heavier workload makes 24 tool calls a turn with content that does not repeat, a 512 KiB output every fifth turn
and a 2.4 MiB output every tenth. Run on machine 2.

- **Nanocode** completed 1, 10, 50, 100 and 250 turns. Strict turn time was 46 to 59 ms. By our count of write calls
  at 9, 10 and 50 turns it wrote 0.72 to 0.79 times the raw content. After a restart, 21 of the newest turn's 24 outputs came back
  byte-identical (85% of that turn's bytes on an ordinary turn, 18% on a turn holding a 2.4 MiB output). The mid-turn kill test re-ran one safe tool call and made no duplicate outside change.
- The Nanocode version named in the scoreboard stores about twice what the 4 December version did here: 74.9 MB after 250 turns
  against 35.6 MB.
- **Pi**, at 1.7.0 and again at 1.8.0, completed 1 turn and stopped at turn 10 with "prompt is too long: 657740 tokens
  > 200000 maximum" (see caveats 3 and 7). Its mid-turn kill test made no duplicate of any kind.
- **Nine turns**, the longest both complete as configured, Nanocode `8e5adef2` against Pi 1.8.0:

| At 9 turns | Nanocode | Pi | Pi is higher by |
|---|---|---|---|
| Turn time, strict, ms | 53 | 341 | 6.4 times |
| Turn time, process, ms | 35 | 104 | 3.0 times |
| Bytes written per turn, our count | 538,846 | 4,430,744 | 8.2 times |
| Bytes written against raw content | 0.79 | 6.5 | |
| Storage per turn | 260,779 | 740,466 | 2.8 times |
| fsyncs per turn, strict | 4.4 | 64.3 | 14.5 times |
| Rows per turn | 5.1 | 378.8 | 74 times |

  This comparison still has Pi keeping every output whole and Nanocode shortening large ones. It was not run with Pi
  at its default limit.

### Limits

- Restart times are warm. These machines do not allow the file cache to be cleared, so the published cold-restart
  figures were not reproduced.
- Timings come from shared cloud machines with network disks and are indicative. Counts are exact.
- Bytes written come from our own count of write calls, not the author's tracer, which these machines cannot load.
- The benchmark was built one commit behind the newest public one.
- Both machines are of the same kind. The 6,400-turn pass has one repeat and no separate fsync-count pass.
- Not run: the Postgres, Cloudflare and Vercel arms, Claude Code, Codex, fx and omp.
- No power-loss test exists to run.
- No eval trial was re-run.
- The scoreboards and summaries under `results/` are written by the author's own scripts. Their fixed wording
  "verified on single bare-metal host" does not apply here: these were cloud machines.

## Requests

For the eval:

1. Publish the transcripts, or let a third party re-run a random sample of trials with the same builds.
2. Finish the Opus 5.5 run before quoting it.
3. Run every row with the same setting for the list of blocked websites, and state it per row.
4. State the Nanocode build for each row.
5. Quote ranges with the rates, and describe the Pi result as a tie.
6. Give the reason `medical-claims-processing` is left out, or include it.
7. Label the cost for the Astra and Sol rows as a list-price estimate.

For the durability benchmark:

8. Tag Nanocode 1.0 and re-run the scoreboard on that tag.
9. Fix the driver build at the newest commit, and publish the exact benchmark commit, date and command for the
   scoreboard run.
10. Show the kill-test results beside the scoreboard, so that "fewer saves" is read with what it costs.
11. Re-run the heavier workload on current versions and give it equal billing with the main one. Run Pi at its
    default output limit as well as the raised one, and say that at the raised one Pi stops at turn 10.
12. Say what share of tool output Nanocode keeps whole on that workload, next to its bytes written.
13. Add a test that cuts the power, or call the strict class "configured for power loss" until one exists.
14. Offer a write count that works without the kernel tracer, so that others can check bytes written on ordinary
    cloud machines.
15. Fix the "Latest" link in the README.

## Reproduction

All scripts and outputs of this re-check are in this folder. Nothing here is the author's own data: the published records
are read from the author's two repositories at the commits named at the top.

| Item | File or folder |
|---|---|
| Eval recount, statistics and checks | `scripts/eval_recheck.py`, `eval/eval_recheck.json`, `eval/eval_timeouts.json`, `eval/harbor_live_check.json` |
| Scoreboard regenerated from the published records | Not copied here, since it is the author's own table. To repeat: run the author's `scoreboard.py` on the published records and compare the output with the published `SCOREBOARD.md` |
| Comparison of published and re-run durability records | `scripts/durability_compare.py`, `results/combined/compare.md`, `results/combined/compare.json` |
| Build, run and write-count scripts for the cloud machines | `scripts/colab/` |
| Main workload, 1 to 1,000 turns, and kill tests | `results/machine1/` |
| Main workload, 6,400 turns | `results/machine2-6400/` |
| Heavier workload | `results/machine2-heavy/`, `results/machine2-heavy-pi180/`, `results/machine2-heavy-9turns/` |
