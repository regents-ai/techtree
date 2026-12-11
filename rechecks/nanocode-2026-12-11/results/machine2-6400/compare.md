## Counts per turn (published | mine | verdict)


### 6,400 turns

| arm | guarantee | rows | fsyncs | storage after close (bytes) | compactions | bytes written, author's tracer | bytes written, my strace count |
|---|---|---|---|---|---|---|---|
| allen-sqlite-strict | strict | 16.01 | 16.01 | match | 6.14 | - | no data | 6,475 | 6,479 | match | 23.00 | 23.00 | match | 231,828 | - | no data | - |
| nc-gatelog-sqlite-strict | strict | 1.01 | 1.01 | match | 1.00 | - | no data | 377.20 | 377.20 | match | 20.00 | 20.00 | match | 1,565 | - | no data | - |
| pi-jsonl-strict | strict | - | - | no data | 30.10 | - | no data | 5,863 | 5,863 | match | 50.00 | 50.00 | match | 13,353 | - | no data | - |
| pi-sqlite-strict | strict | 54.18 | 54.18 | match | 12.42 | - | no data | 5,834 | 5,834 | match | 50.00 | 50.00 | match | 570,201 | - | no data | - |
| nc-gatelog-sqlite-process | process | 1.01 | 1.01 | match | 0.00 | - | no data | 377.20 | 377.20 | match | 20.00 | 20.00 | match | 1,565 | - | no data | - |
| pi-jsonl-process | process | - | - | no data | 0.00 | - | no data | 5,865 | 5,863 | match | 50.00 | 50.00 | match | 13,355 | - | no data | - |
| pi-sqlite-process | process | 54.18 | 54.18 | match | 0.40 | - | no data | 5,834 | 5,834 | match | 50.00 | 50.00 | match | 570,201 | - | no data | - |
| allen-mem | none | - | - | no data | - | - | no data | - | - | no data | 23.00 | 23.00 | match | 0.00 | - | no data | - |
| allen-sqlite-tmpfs | none | - | - | no data | - | - | no data | - | - | no data | 23.00 | 23.00 | match | 0.00 | - | no data | - |
| nc-mem | none | - | - | no data | 0.00 | - | no data | 0.00 | 0.00 | match | 20.00 | 20.00 | match | 0.00 | - | no data | - |
| pi-mem | none | - | - | no data | - | - | no data | - | - | no data | 50.00 | 50.00 | match | 0.00 | - | no data | - |

## Work done per turn, as each driver reports it (published | mine | verdict)


### 6,400 turns

| arm | model requests | tool calls | bytes sent to the model | raw content bytes | bytes passed to write calls (wchar) |
|---|---|---|---|---|---|
| allen-sqlite-strict | - | - | no data | - | - | no data | - | - | no data | - | - | no data | 231,828 | 231,726 | match |
| nc-gatelog-sqlite-strict | 2.00 | 2.00 | match | 1.00 | 1.00 | match | 674,536 | 674,518 | match | 481.84 | 481.84 | match | 3,982 | 3,982 | match |
| pi-jsonl-strict | 2.01 | 2.01 | match | - | - | no data | - | - | no data | - | - | no data | 15,939 | 15,950 | match |
| pi-sqlite-strict | 2.01 | 2.01 | match | - | - | no data | - | - | no data | - | - | no data | 573,477 | 573,477 | match |
| nc-gatelog-sqlite-process | 2.00 | 2.00 | match | 1.00 | 1.00 | match | 674,536 | 674,518 | match | 481.84 | 481.84 | match | 3,982 | 3,982 | match |
| pi-jsonl-process | 2.01 | 2.01 | match | - | - | no data | - | - | no data | - | - | no data | 14,971 | 14,971 | match |
| pi-sqlite-process | 2.01 | 2.01 | match | - | - | no data | - | - | no data | - | - | no data | 573,477 | 573,477 | match |
| allen-mem | - | - | no data | - | - | no data | - | - | no data | - | - | no data | - | - | no data |
| allen-sqlite-tmpfs | - | - | no data | - | - | no data | - | - | no data | - | - | no data | - | - | no data |
| nc-mem | 2.00 | 2.00 | match | 1.00 | 1.00 | match | 674,536 | 674,518 | match | 481.84 | 481.84 | match | 0.00 | 0.00 | match |
| pi-mem | 2.01 | 2.01 | match | - | - | no data | - | - | no data | - | - | no data | 0.00 | 0.00 | match |

Count tally: {'match': 24, 'shape match': 26}

## Timings (ms per turn, median of repeats): published reference machine | my Colab machine


### 6,400 turns

| arm | guarantee | turn ms published | turn ms mine | restart ms published (cold) | restart ms mine (caches not cleared) |
|---|---|---|---|---|---|
| allen-sqlite-strict | strict | 1.464 | 25.335 | 651.98 | 264.04 |
| nc-gatelog-sqlite-strict | strict | 0.714 | 4.008 | 13.16 | 13.46 |
| pi-jsonl-strict | strict | 9.412 | 119.405 | 499.12 | 872.08 |
| pi-sqlite-strict | strict | 6.000 | 55.002 | 20.99 | 56.07 |
| nc-gatelog-sqlite-process | process | 0.641 | 1.316 | 12.61 | 14.69 |
| pi-jsonl-process | process | 5.277 | 16.058 | 502.60 | 887.23 |
| pi-sqlite-process | process | 5.194 | 10.544 | 20.72 | 46.96 |
| allen-mem | none | 6.553 | 17.577 | - | - |
| allen-sqlite-tmpfs | none | 1.200 | 2.630 | - | - |
| nc-mem | none | 0.806 | 1.028 | - | - |
| pi-mem | none | 2.529 | 5.011 | - | - |

## Gaps: how many times slower than Nanocode in the same guarantee class (turn ms)

| turns | class | rival | published | mine | same winner |
|---|---|---|---|---|---|
| 6,400 | strict | allen-sqlite-strict | 2.05x | 6.32x | yes |
| 6,400 | strict | pi-jsonl-strict | 13.18x | 29.79x | yes |
| 6,400 | strict | pi-sqlite-strict | 8.40x | 13.72x | yes |
| 6,400 | process | pi-jsonl-process | 8.23x | 12.20x | yes |
| 6,400 | process | pi-sqlite-process | 8.10x | 8.01x | yes |
| 6,400 | none | allen-mem | 8.12x | 17.10x | yes |
| 6,400 | none | allen-sqlite-tmpfs | 1.49x | 2.56x | yes |
| 6,400 | none | pi-mem | 3.14x | 4.87x | yes |

## Cost of one fsync, estimated from each strict/process pair (ms)

- published, nc-gatelog-sqlite-strict at 1,000 turns: 0.111 ms per fsync
- published, pi-sqlite-strict at 1,000 turns: 0.072 ms per fsync
- published, pi-jsonl-strict at 1,000 turns: 0.137 ms per fsync
