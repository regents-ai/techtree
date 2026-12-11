# Workload T (Heavy Parallel Tool-Calling Durability) Summary

Host: `0f6d6d0b6262` (all 46 rows verified on single host)

Written / turn reports device-level bytes across every backend (device_write_bytes for Postgres WAL + flushed relation pages; block_write_bytes for DO/Worker; /proc block write_bytes for native stores). ʷ marks pre-#139 Postgres runs with WAL page writes only (without flushed relation pages).

## N = 1 turns (24 tool calls)

| Arm | Guarantee | Exec mode | Turn ms | Tool ms | Harness ms | Cold resume ms | Peak mem | Written / turn | Disk | Rows / turn | Max DO val | Retention | Status |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `nc-gatelog-sqlite-process` | process | in_process | 31.38 | 1.82 | 29.56 | 7.5 | 13.0 MB | 2.05 MB | 559.0 KB | 6.0 | - | 85.4% | OK |
| `nc-gatelog-sqlite-strict` | strict | in_process | 45.53 | 2.12 | 43.41 | 7.6 | 12.5 MB | 2.07 MB | 559.0 KB | 6.0 | - | 85.4% | OK |
| `nc-mem` | none | in_process | 25.31 | 1.79 | 23.52 | - | 12.4 MB | 0 B | 0 B | - | - | - | OK |
| `pi-mem` | none | in_process | 106.42 | 15.52 | 90.91 | - | 93.7 MB | 0 B | - | - | - | - | OK |
| `pi-sqlite-process` | process | in_process | 136.36 | 15.05 | 121.31 | 56.6 | 96.8 MB | 4.14 MB | 780.0 KB | 366.0 | 129.7 KB | 100.0% | OK |
| `pi-sqlite-strict` | strict | in_process | 385.26 | 14.77 | 370.49 | 83.6 | 93.7 MB | 4.37 MB | 780.0 KB | 366.0 | 129.7 KB | 100.0% | OK |

## N = 10 turns (240 tool calls)

| Arm | Guarantee | Exec mode | Turn ms | Tool ms | Harness ms | Cold resume ms | Peak mem | Written / turn | Disk | Rows / turn | Max DO val | Retention | Status |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `nc-gatelog-sqlite-process` | process | in_process | 41.22 | 2.56 | 38.66 | 7.1 | 24.4 MB | 671.2 KB | 3.32 MB | 5.1 | - | 18.1% | OK |
| `nc-gatelog-sqlite-strict` | strict | in_process | 59.38 | 2.67 | 56.72 | 7.5 | 24.5 MB | 834.8 KB | 3.32 MB | 5.1 | - | 18.1% | OK |
| `nc-mem` | none | in_process | 28.37 | 2.44 | 25.94 | - | 25.8 MB | 0 B | 0 B | - | - | - | OK |
| `pi-mem` | - | in_process | DNF | - | - | - | - | - | - | - | - | - | DNF: exit=1 |
| `pi-sqlite-process` | - | in_process | DNF | - | - | - | - | - | - | - | - | - | DNF: exit=1 |
| `pi-sqlite-strict` | - | in_process | DNF | - | - | - | - | - | - | - | - | - | DNF: exit=1 |

## N = 50 turns (1,200 tool calls)

| Arm | Guarantee | Exec mode | Turn ms | Tool ms | Harness ms | Cold resume ms | Peak mem | Written / turn | Disk | Rows / turn | Max DO val | Retention | Status |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `nc-gatelog-sqlite-process` | process | in_process | 41.61 | 2.58 | 39.03 | 7.4 | 27.9 MB | 395.4 KB | 15.18 MB | 5.0 | - | 18.1% | OK |
| `nc-gatelog-sqlite-strict` | strict | in_process | 54.91 | 2.65 | 52.26 | 8.1 | 27.9 MB | 682.1 KB | 15.18 MB | 5.0 | - | 18.1% | OK |
| `nc-mem` | none | in_process | 29.37 | 2.46 | 26.91 | - | 40.4 MB | 0 B | 0 B | - | - | - | OK |
| `pi-mem` | - | in_process | DNF | - | - | - | - | - | - | - | - | - | DNF: skipped (DNF at N=10: exit=1) |
| `pi-sqlite-process` | - | in_process | DNF | - | - | - | - | - | - | - | - | - | DNF: skipped (DNF at N=10: exit=1) |
| `pi-sqlite-strict` | - | in_process | DNF | - | - | - | - | - | - | - | - | - | DNF: skipped (DNF at N=10: exit=1) |

## N = 100 turns (2,400 tool calls)

| Arm | Guarantee | Exec mode | Turn ms | Tool ms | Harness ms | Cold resume ms | Peak mem | Written / turn | Disk | Rows / turn | Max DO val | Retention | Status |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `nc-gatelog-sqlite-process` | process | in_process | 41.52 | 2.54 | 38.98 | 8.7 | 28.0 MB | 350.1 KB | 30.04 MB | 5.0 | - | 18.1% | OK |
| `nc-gatelog-sqlite-strict` | strict | in_process | 54.51 | 2.62 | 51.89 | 7.5 | 28.0 MB | 664.8 KB | 30.04 MB | 5.0 | - | 18.1% | OK |
| `nc-mem` | none | in_process | 29.30 | 2.43 | 26.86 | - | 58.1 MB | 0 B | 0 B | - | - | - | OK |
| `pi-mem` | - | in_process | DNF | - | - | - | - | - | - | - | - | - | DNF: skipped (DNF at N=10: exit=1) |
| `pi-sqlite-process` | - | in_process | DNF | - | - | - | - | - | - | - | - | - | DNF: skipped (DNF at N=10: exit=1) |
| `pi-sqlite-strict` | - | in_process | DNF | - | - | - | - | - | - | - | - | - | DNF: skipped (DNF at N=10: exit=1) |

## N = 250 turns (6,000 tool calls)

| Arm | Guarantee | Exec mode | Turn ms | Tool ms | Harness ms | Cold resume ms | Peak mem | Written / turn | Disk | Rows / turn | Max DO val | Retention | Status |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `nc-gatelog-sqlite-process` | process | in_process | 42.19 | 2.58 | 39.61 | 8.5 | 29.7 MB | 323.9 KB | 74.90 MB | 5.0 | - | 18.1% | OK |
| `nc-gatelog-sqlite-strict` | strict | in_process | 55.41 | 2.68 | 52.73 | 8.1 | 30.8 MB | 656.4 KB | 74.90 MB | 5.0 | - | 18.1% | OK |
| `nc-mem` | none | in_process | 29.77 | 2.48 | 27.28 | - | 113.6 MB | 0 B | 0 B | - | - | - | OK |
| `pi-mem` | - | in_process | DNF | - | - | - | - | - | - | - | - | - | DNF: skipped (DNF at N=10: exit=1) |
| `pi-sqlite-process` | - | in_process | DNF | - | - | - | - | - | - | - | - | - | DNF: skipped (DNF at N=10: exit=1) |
| `pi-sqlite-strict` | - | in_process | DNF | - | - | - | - | - | - | - | - | - | DNF: skipped (DNF at N=10: exit=1) |

## Mid-Turn Crash Recovery (kill/evict after Round 1 of 3, post-edit)

| Arm | Pending on reopen | Dup tools | Dup external | State parity | Retention | Behavior |
|---|---:|---:|---:|---|---:|---|
| `nc-gatelog-sqlite-strict` | 1 | 1 | 0 | True | - | mid_turn_resume_replayed_safe_tools |
| `pi-sqlite-strict` | - | 0 | 0 | True | - | exact_mid_turn_resume_zero_dupes |
