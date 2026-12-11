# Workload F (Failure, Crash-Recovery & Parallel Tool-Call Tradeoffs) Summary

Host: `956493ea0738` (Intel(R) Xeon(R) CPU @ 2.20GHz; all 36 rows verified on single bare-metal host)

## Harness Versions & Guarantees

| Arm | Harness | Version | Guarantee | Storage |
|---|---|---|---|---|
| `nc-gatelog-sqlite-strict` | nanocode | `8e5adef2cafedfd017dac3ebbb9945f55580f0a4` | strict | gatelog |
| `nc-gatelog-sqlite-process` | nanocode | `8e5adef2cafedfd017dac3ebbb9945f55580f0a4` | process | gatelog |
| `pi-sqlite-strict` | pi-durable | `1.8.0` | strict | pi-durable sqlite (WAL, synchronous=FULL) |
| `pi-sqlite-process` | pi-durable | `1.8.0` | process | pi-durable sqlite (WAL, synchronous=NORMAL) |

## F1: Mid-Parallel-Read-Batch SIGKILL (8 parallel reads; SIGKILL after 5/8 complete)

| Arm | Auto-resumed | Pre-crash done | Completed re-executed | Remaining done | Wasted work | Turn 1 done | Recovery ms | Post-rec T2 ms | Consistent | Behavior |
|---|---|---:|---:|---:|---:|---|---:|---:|---|---|
| `nc-gatelog-sqlite-strict` | False | 5/5 | 5/5 | 3/3 | 100% | True | 143.2 | 18.6 | True | `round_coalesced_replayed_completed_reads` |
| `nc-gatelog-sqlite-process` | False | 5/5 | 5/5 | 3/3 | 100% | True | 133.6 | 13.9 | True | `round_coalesced_replayed_completed_reads` |
| `pi-sqlite-strict` | True | 5/5 | 0/5 | 3/3 | 0% | True | 186.8 | 103.9 | True | `per_task_resume_zero_replay` |
| `pi-sqlite-process` | True | 5/5 | 0/5 | 3/3 | 0% | True | 123.0 | 36.1 | True | `per_task_resume_zero_replay` |

## F2: Long Multi-Round Read Chain SIGKILL (6 consecutive read rounds; SIGKILL after round 5)

| Arm | Auto-resumed | Pre-crash rounds | Surviving rounds | Re-executed rounds | Re-executed tools | Wasted work | Turn 1 done | Recovery ms | Post-rec T2 ms | Behavior |
|---|---|---:|---:|---:|---:|---:|---|---:|---:|---|
| `nc-gatelog-sqlite-strict` | True | 5/5 | 3/5 | 2 | 4 | 40% | True | 87.8 | 21.1 | `partial_round_checkpoint_survived` |
| `nc-gatelog-sqlite-process` | True | 5/5 | 3/5 | 2 | 4 | 40% | True | 82.3 | 13.2 | `partial_round_checkpoint_survived` |
| `pi-sqlite-strict` | True | 5/5 | 5/5 | 0 | 0 | 0% | True | 2224.8 | 108.3 | `every_round_persisted_zero_replay` |
| `pi-sqlite-process` | True | 5/5 | 5/5 | 0 | 0 | 0% | True | 2115.3 | 38.2 | `every_round_persisted_zero_replay` |

## F3: Mid-External-Side-Effect SIGKILL (Payment ledger write -> SIGKILL before reply commits)

| Arm | Dup side effects (reopen) | Dup side effects (retry) | Orphaned on reopen | Reconciled receipt | Turn 1 done on reopen | Strict idempotency | Recovery ms | Post-rec T2 ms | Behavior |
|---|---:|---:|---:|---|---|---|---:|---:|---|
| `nc-gatelog-sqlite-strict` | 0 | 0 | 0 | True | True | True | 10.7 | 16.3 | `turngate_reconciled_receipt_zero_dupes` |
| `nc-gatelog-sqlite-process` | 0 | 0 | 0 | True | True | True | 5.3 | 13.9 | `turngate_reconciled_receipt_zero_dupes` |
| `pi-sqlite-strict` | 0 | 0 | 0 | False | True | False | 128.8 | 114.3 | `unsafe_replay_refused_unreconciled_zero_dupes` |
| `pi-sqlite-process` | 0 | 0 | 0 | False | True | False | 80.6 | 38.8 | `unsafe_replay_refused_unreconciled_zero_dupes` |

## F4: Mid-Stream Partial-Token SIGKILL (F4a) & Truncated Tail Frame Corruption (F4b)

| Arm | F4a Surviving partial tokens | F4a Clean recovery | F4b Corrupted target | F4b Clean reopen (no repair) | F4b Prior turns intact | F4b Zero corrupt | F4b Recovery ms | F4b Post-rec T2 ms |
|---|---:|---|---|---|---:|---|---:|---:|
| `nc-gatelog-sqlite-strict` | 0/26 | True | `nanocode.sqlite-wal` | True | 2/2 | True | 3.3 | 21.0 |
| `nc-gatelog-sqlite-process` | 0/26 | True | `nanocode.sqlite-wal` | True | 2/2 | True | 3.0 | 13.0 |
| `pi-sqlite-strict` | 18/26 | True | `pi.sqlite-wal` | True | 2/2 | True | 30.8 | 2141.3 |
| `pi-sqlite-process` | 17/26 | True | `pi.sqlite-wal` | True | 2/2 | True | 24.8 | 2071.3 |

## Matched Cost-of-Durability: Fast Composite (N=10 turns, 19 tools/turn, 0 ms stream delay)

| Arm | Guarantee | Tool mode | Turn ms | Tool exec ms/turn | Harness ms/turn | Written / turn | Fsyncs / turn | Total fsyncs | Disk after close | Rows / turn | Peak RSS |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `nc-gatelog-sqlite-strict` | strict | `in_process` | 48.25 | 0.00 | 48.25 | 146.4 KB | 3.5 | 35 | 147.0 KB | 3.4 | 34.5 MB |
| `nc-gatelog-sqlite-process` | process | `in_process` | 31.00 | 0.00 | 31.00 | 133.6 KB | 0.0 | 0 | 147.0 KB | 3.4 | 34.5 MB |
| `pi-sqlite-strict` | strict | `in_process` | 559.18 | 0.00 | 559.19 | 3.73 MB | 82.7 | 827 | 1.11 MB | 326.8 | 160.9 MB |
| `pi-sqlite-process` | process | `in_process` | 134.65 | 0.00 | 134.65 | 3.43 MB | 3.2 | 32 | 1.11 MB | 326.8 | 154.6 MB |

## Matched Cost-of-Durability: Streaming Composite (N=5 turns, 19 tools/turn, 1,250 ms streamed reply)

| Arm | Guarantee | Tool mode | Turn ms | Tool exec ms/turn | Harness ms/turn | Written / turn | Fsyncs / turn | Total fsyncs | Disk after close | Rows / turn | Peak RSS |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `nc-gatelog-sqlite-strict` | strict | `in_process` | 1299.45 | 0.00 | 49.45 | 131.2 KB | 3.8 | 19 | 75.0 KB | 3.4 | 19.9 MB |
| `nc-gatelog-sqlite-process` | process | `in_process` | 1282.71 | 0.00 | 32.71 | 118.4 KB | 0.0 | 0 | 75.0 KB | 3.4 | 19.9 MB |
| `pi-sqlite-strict` | strict | `in_process` | 1837.79 | 0.00 | 587.80 | 3.71 MB | 84.4 | 422 | 624.0 KB | 327.2 | 120.3 MB |
| `pi-sqlite-process` | process | `in_process` | 1405.18 | 0.00 | 155.18 | 3.40 MB | 4.0 | 20 | 624.0 KB | 327.2 | 121.8 MB |
