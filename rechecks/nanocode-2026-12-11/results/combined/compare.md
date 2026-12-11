## Counts per turn (published | mine | verdict)


### 1 turns

| arm | guarantee | rows | fsyncs | storage after close (bytes) | compactions | bytes written, author's tracer | bytes written, my strace count |
|---|---|---|---|---|---|---|---|
| allen-sqlite-strict | strict | 22.00 | 22.00 | match | 20.00 | 20.00 | match | 90,112 | 90,112 | match | - | - | no data | 387,292 | - | no data | - |
| nc-gatelog-sqlite-strict | strict | 3.00 | 3.00 | match | 5.00 | 5.00 | match | 5,120 | 5,120 | match | - | - | no data | 13,712 | - | no data | - |
| pi-jsonl-strict | strict | - | - | no data | 35.00 | 35.00 | match | 7,887 | 7,888 | match | 0.00 | 0.00 | match | 14,838 | - | no data | - |
| pi-sqlite-strict | strict | 78.00 | 78.00 | match | 22.00 | 22.00 | match | 122,880 | 122,880 | match | 0.00 | 0.00 | match | 807,340 | - | no data | - |
| nc-gatelog-sqlite-process | process | 3.00 | 3.00 | match | 0.00 | 0.00 | match | 5,120 | 5,120 | match | - | - | no data | 13,712 | - | no data | - |
| pi-jsonl-process | process | - | - | no data | 0.00 | 0.00 | match | 7,887 | 7,886 | match | 0.00 | 0.00 | match | 14,838 | - | no data | - |
| pi-sqlite-process | process | 78.00 | 78.00 | match | 8.00 | 8.00 | match | 122,880 | 122,880 | match | 0.00 | 0.00 | match | 807,340 | - | no data | - |
| allen-mem | none | - | - | no data | - | - | no data | - | - | no data | - | - | no data | 0.00 | - | no data | - |
| allen-sqlite-tmpfs | none | - | - | no data | - | - | no data | - | - | no data | - | - | no data | 0.00 | - | no data | - |
| nc-mem | none | - | - | no data | 0.00 | 0.00 | match | 0.00 | 0.00 | match | - | - | no data | 0.00 | - | no data | - |
| pi-mem | none | - | - | no data | - | - | no data | - | - | no data | 0.00 | 0.00 | match | 0.00 | - | no data | - |

### 100 turns

| arm | guarantee | rows | fsyncs | storage after close (bytes) | compactions | bytes written, author's tracer | bytes written, my strace count |
|---|---|---|---|---|---|---|---|
| allen-sqlite-strict | strict | 16.06 | 16.06 | match | 6.26 | 6.26 | match | 7,045 | 7,086 | match | - | - | no data | 175,085 | - | no data | 175,085 | 174,342 | match |
| nc-gatelog-sqlite-strict | strict | 1.02 | 1.02 | match | 1.04 | 1.04 | match | 220.16 | 220.16 | match | - | - | no data | 1,185 | - | no data | 1,185 | 1,185 | match |
| pi-jsonl-strict | strict | - | - | no data | 30.05 | 30.05 | match | 5,776 | 5,777 | match | 0.00 | 0.00 | match | 13,043 | - | no data | 13,043 | 13,044 | match |
| pi-sqlite-strict | strict | 54.24 | 54.24 | match | 12.46 | 12.46 | match | 6,840 | 6,840 | match | 0.00 | 0.00 | match | 530,896 | - | no data | 530,896 | 530,896 | match |
| nc-gatelog-sqlite-process | process | 1.02 | 1.02 | match | 0.00 | 0.00 | match | 220.16 | 220.16 | match | - | - | no data | 1,185 | - | no data | 1,185 | 1,185 | match |
| pi-jsonl-process | process | - | - | no data | 0.00 | 0.00 | match | 5,776 | 5,776 | match | 0.00 | 0.00 | match | 13,043 | - | no data | 13,043 | 13,044 | match |
| pi-sqlite-process | process | 54.24 | 54.24 | match | 0.44 | 0.44 | match | 6,840 | 6,840 | match | 0.00 | 0.00 | match | 530,896 | - | no data | 530,896 | 530,896 | match |
| allen-mem | none | - | - | no data | - | - | no data | - | - | no data | - | - | no data | 0.00 | - | no data | - |
| allen-sqlite-tmpfs | none | - | - | no data | - | - | no data | - | - | no data | - | - | no data | 0.00 | - | no data | - |
| nc-mem | none | - | - | no data | 0.00 | 0.00 | match | 0.00 | 0.00 | match | - | - | no data | 0.00 | - | no data | - |
| pi-mem | none | - | - | no data | - | - | no data | - | - | no data | 0.00 | 0.00 | match | 0.00 | - | no data | - |

### 1,000 turns

| arm | guarantee | rows | fsyncs | storage after close (bytes) | compactions | bytes written, author's tracer | bytes written, my strace count |
|---|---|---|---|---|---|---|---|
| allen-sqlite-strict | strict | 16.01 | 16.01 | match | 6.15 | 6.15 | match | 6,472 | 6,488 | match | 3.00 | 3.00 | match | 204,349 | - | no data | 204,349 | 205,258 | match |
| nc-gatelog-sqlite-strict | strict | 1.01 | 1.01 | match | 1.01 | 1.01 | match | 224.26 | 224.26 | match | 3.00 | 3.00 | match | 1,240 | - | no data | 1,240 | 1,240 | match |
| pi-jsonl-strict | strict | - | - | no data | 30.08 | 30.08 | match | 5,818 | 5,817 | match | 6.00 | 6.00 | match | 13,217 | - | no data | 13,217 | 13,216 | match |
| pi-sqlite-strict | strict | 54.16 | 54.16 | match | 12.42 | 12.42 | match | 5,890 | 5,890 | match | 6.00 | 6.00 | match | 562,638 | - | no data | 562,638 | 562,638 | match |
| nc-gatelog-sqlite-process | process | 1.01 | 1.01 | match | 0.00 | 0.00 | match | 224.26 | 224.26 | match | 3.00 | 3.00 | match | 1,240 | - | no data | 1,240 | 1,240 | match |
| pi-jsonl-process | process | - | - | no data | 0.00 | 0.00 | match | 5,818 | 5,818 | match | 6.00 | 6.00 | match | 13,217 | - | no data | 13,217 | 13,218 | match |
| pi-sqlite-process | process | 54.16 | 54.16 | match | 0.40 | 0.40 | match | 5,890 | 5,890 | match | 6.00 | 6.00 | match | 562,638 | - | no data | 562,638 | 562,638 | match |
| allen-mem | none | - | - | no data | - | - | no data | - | - | no data | 3.00 | 3.00 | match | 0.00 | - | no data | - |
| allen-sqlite-tmpfs | none | - | - | no data | - | - | no data | - | - | no data | 3.00 | 3.00 | match | 0.00 | - | no data | - |
| nc-mem | none | - | - | no data | 0.00 | 0.00 | match | 0.00 | 0.00 | match | 3.00 | 3.00 | match | 0.00 | - | no data | - |
| pi-mem | none | - | - | no data | - | - | no data | - | - | no data | 6.00 | 6.00 | match | 0.00 | - | no data | - |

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


### 1 turns

| arm | model requests | tool calls | bytes sent to the model | raw content bytes | bytes passed to write calls (wchar) |
|---|---|---|---|---|---|
| allen-sqlite-strict | - | - | no data | - | - | no data | - | - | no data | - | - | no data | 387,300 | 387,300 | match |
| nc-gatelog-sqlite-strict | 2.00 | 2.00 | match | 1.00 | 1.00 | match | 14,017 | 13,999 | match | 5,230 | 5,230 | match | 14,129 | 14,138 | match |
| pi-jsonl-strict | 2.00 | 2.00 | match | - | - | no data | - | - | no data | - | - | no data | 18,302 | 18,375 | match |
| pi-sqlite-strict | 2.00 | 2.00 | match | - | - | no data | - | - | no data | - | - | no data | 807,356 | 807,364 | match |
| nc-gatelog-sqlite-process | 2.00 | 2.00 | match | 1.00 | 1.00 | match | 14,017 | 13,999 | match | 5,230 | 5,230 | match | 14,137 | 14,138 | match |
| pi-jsonl-process | 2.00 | 2.00 | match | - | - | no data | - | - | no data | - | - | no data | 17,086 | 18,045 | differs |
| pi-sqlite-process | 2.00 | 2.00 | match | - | - | no data | - | - | no data | - | - | no data | 807,356 | 807,356 | match |
| allen-mem | - | - | no data | - | - | no data | - | - | no data | - | - | no data | - | - | no data |
| allen-sqlite-tmpfs | - | - | no data | - | - | no data | - | - | no data | - | - | no data | - | - | no data |
| nc-mem | 2.00 | 2.00 | match | 1.00 | 1.00 | match | 14,017 | 13,999 | match | 5,230 | 5,230 | match | 0.00 | 0.00 | match |
| pi-mem | 2.00 | 2.00 | match | - | - | no data | - | - | no data | - | - | no data | 0.00 | 0.00 | match |

### 100 turns

| arm | model requests | tool calls | bytes sent to the model | raw content bytes | bytes passed to write calls (wchar) |
|---|---|---|---|---|---|
| allen-sqlite-strict | - | - | no data | - | - | no data | - | - | no data | - | - | no data | 175,085 | 173,477 | match |
| nc-gatelog-sqlite-strict | 2.00 | 2.00 | match | 1.00 | 1.00 | match | 219,541 | 219,523 | match | 527.50 | 527.50 | match | 2,654 | 2,654 | match |
| pi-jsonl-strict | 2.00 | 2.00 | match | - | - | no data | - | - | no data | - | - | no data | 15,626 | 15,624 | match |
| pi-sqlite-strict | 2.00 | 2.00 | match | - | - | no data | - | - | no data | - | - | no data | 530,896 | 530,896 | match |
| nc-gatelog-sqlite-process | 2.00 | 2.00 | match | 1.00 | 1.00 | match | 219,541 | 219,523 | match | 527.50 | 527.50 | match | 2,654 | 2,654 | match |
| pi-jsonl-process | 2.00 | 2.00 | match | - | - | no data | - | - | no data | - | - | no data | 14,664 | 14,667 | match |
| pi-sqlite-process | 2.00 | 2.00 | match | - | - | no data | - | - | no data | - | - | no data | 530,896 | 530,896 | match |
| allen-mem | - | - | no data | - | - | no data | - | - | no data | - | - | no data | - | - | no data |
| allen-sqlite-tmpfs | - | - | no data | - | - | no data | - | - | no data | - | - | no data | - | - | no data |
| nc-mem | 2.00 | 2.00 | match | 1.00 | 1.00 | match | 219,541 | 219,523 | match | 527.50 | 527.50 | match | 0.00 | 0.00 | match |
| pi-mem | 2.00 | 2.00 | match | - | - | no data | - | - | no data | - | - | no data | 0.00 | 0.00 | match |

### 1,000 turns

| arm | model requests | tool calls | bytes sent to the model | raw content bytes | bytes passed to write calls (wchar) |
|---|---|---|---|---|---|
| allen-sqlite-strict | - | - | no data | - | - | no data | - | - | no data | - | - | no data | 204,349 | 205,366 | match |
| nc-gatelog-sqlite-strict | 2.00 | 2.00 | match | 1.00 | 1.00 | match | 651,468 | 651,450 | match | 485.80 | 485.80 | match | 3,417 | 3,417 | match |
| pi-jsonl-strict | 2.01 | 2.01 | match | - | - | no data | - | - | no data | - | - | no data | 15,805 | 15,814 | match |
| pi-sqlite-strict | 2.01 | 2.01 | match | - | - | no data | - | - | no data | - | - | no data | 565,602 | 565,602 | match |
| nc-gatelog-sqlite-process | 2.00 | 2.00 | match | 1.00 | 1.00 | match | 651,468 | 651,450 | match | 485.80 | 485.80 | match | 3,417 | 3,417 | match |
| pi-jsonl-process | 2.01 | 2.01 | match | - | - | no data | - | - | no data | - | - | no data | 14,834 | 14,836 | match |
| pi-sqlite-process | 2.01 | 2.01 | match | - | - | no data | - | - | no data | - | - | no data | 565,602 | 565,602 | match |
| allen-mem | - | - | no data | - | - | no data | - | - | no data | - | - | no data | - | - | no data |
| allen-sqlite-tmpfs | - | - | no data | - | - | no data | - | - | no data | - | - | no data | - | - | no data |
| nc-mem | 2.00 | 2.00 | match | 1.00 | 1.00 | match | 651,468 | 651,450 | match | 485.80 | 485.80 | match | 0.00 | 0.00 | match |
| pi-mem | 2.01 | 2.01 | match | - | - | no data | - | - | no data | - | - | no data | 0.00 | 0.00 | match |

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

Count tally: {'match': 108, 'strace match': 14, 'shape match': 103, 'shape differs': 1}

## Timings (ms per turn, median of repeats): published reference machine | my Colab machine


### 1 turns

| arm | guarantee | turn ms published | turn ms mine | restart ms published (cold) | restart ms mine (caches not cleared) |
|---|---|---|---|---|---|
| allen-sqlite-strict | strict | 1.962 | 32.208 | 2.27 | 19.10 |
| nc-gatelog-sqlite-strict | strict | 1.431 | 8.142 | 1.87 | 3.64 |
| pi-jsonl-strict | strict | 27.520 | 241.772 | 18.11 | 87.96 |
| pi-sqlite-strict | strict | 19.943 | 136.503 | 16.07 | 72.96 |
| nc-gatelog-sqlite-process | process | 1.262 | 2.963 | 1.80 | 3.49 |
| pi-jsonl-process | process | 21.699 | 90.525 | 16.77 | 54.90 |
| pi-sqlite-process | process | 18.182 | 56.351 | 16.07 | 57.65 |
| allen-mem | none | 0.159 | 0.458 | - | - |
| allen-sqlite-tmpfs | none | 1.313 | 2.066 | - | - |
| nc-mem | none | 0.750 | 2.153 | - | - |
| pi-mem | none | 15.004 | 54.443 | - | - |

### 100 turns

| arm | guarantee | turn ms published | turn ms mine | restart ms published (cold) | restart ms mine (caches not cleared) |
|---|---|---|---|---|---|
| allen-sqlite-strict | strict | 1.391 | 34.490 | 8.17 | 24.23 |
| nc-gatelog-sqlite-strict | strict | 0.734 | 6.833 | 6.44 | 14.46 |
| pi-jsonl-strict | strict | 9.969 | 177.756 | 34.42 | 135.46 |
| pi-sqlite-strict | strict | 5.648 | 80.611 | 25.15 | 80.23 |
| nc-gatelog-sqlite-process | process | 0.597 | 1.506 | 6.72 | 14.50 |
| pi-jsonl-process | process | 5.903 | 25.997 | 36.45 | 118.70 |
| pi-sqlite-process | process | 4.984 | 16.356 | 23.05 | 63.43 |
| allen-mem | none | 0.223 | 0.665 | - | - |
| allen-sqlite-tmpfs | none | 1.194 | 2.095 | - | - |
| nc-mem | none | 0.319 | 1.204 | - | - |
| pi-mem | none | 2.406 | 9.097 | - | - |

### 1,000 turns

| arm | guarantee | turn ms published | turn ms mine | restart ms published (cold) | restart ms mine (caches not cleared) |
|---|---|---|---|---|---|
| allen-sqlite-strict | strict | 1.347 | 34.101 | 100.85 | 80.45 |
| nc-gatelog-sqlite-strict | strict | 0.747 | 7.028 | 5.36 | 10.31 |
| pi-jsonl-strict | strict | 9.675 | 180.610 | 121.20 | 357.17 |
| pi-sqlite-strict | strict | 6.086 | 81.985 | 38.87 | 99.06 |
| nc-gatelog-sqlite-process | process | 0.635 | 1.725 | 6.01 | 10.55 |
| pi-jsonl-process | process | 5.562 | 29.467 | 116.03 | 331.24 |
| pi-sqlite-process | process | 5.221 | 17.935 | 32.76 | 81.02 |
| allen-mem | none | 1.193 | 4.625 | - | - |
| allen-sqlite-tmpfs | none | 1.096 | 3.344 | - | - |
| nc-mem | none | 0.342 | 1.239 | - | - |
| pi-mem | none | 2.884 | 9.806 | - | - |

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
| 1 | strict | allen-sqlite-strict | 1.37x | 3.96x | yes |
| 1 | strict | pi-jsonl-strict | 19.23x | 29.69x | yes |
| 1 | strict | pi-sqlite-strict | 13.94x | 16.77x | yes |
| 1 | process | pi-jsonl-process | 17.19x | 30.55x | yes |
| 1 | process | pi-sqlite-process | 14.41x | 19.02x | yes |
| 1 | none | allen-mem | 0.21x | 0.21x | yes |
| 1 | none | allen-sqlite-tmpfs | 1.75x | 0.96x | NO |
| 1 | none | pi-mem | 20.01x | 25.29x | yes |
| 100 | strict | allen-sqlite-strict | 1.90x | 5.05x | yes |
| 100 | strict | pi-jsonl-strict | 13.58x | 26.01x | yes |
| 100 | strict | pi-sqlite-strict | 7.69x | 11.80x | yes |
| 100 | process | pi-jsonl-process | 9.89x | 17.26x | yes |
| 100 | process | pi-sqlite-process | 8.35x | 10.86x | yes |
| 100 | none | allen-mem | 0.70x | 0.55x | yes |
| 100 | none | allen-sqlite-tmpfs | 3.74x | 1.74x | yes |
| 100 | none | pi-mem | 7.54x | 7.56x | yes |
| 1,000 | strict | allen-sqlite-strict | 1.80x | 4.85x | yes |
| 1,000 | strict | pi-jsonl-strict | 12.95x | 25.70x | yes |
| 1,000 | strict | pi-sqlite-strict | 8.15x | 11.67x | yes |
| 1,000 | process | pi-jsonl-process | 8.76x | 17.08x | yes |
| 1,000 | process | pi-sqlite-process | 8.22x | 10.40x | yes |
| 1,000 | none | allen-mem | 3.49x | 3.73x | yes |
| 1,000 | none | allen-sqlite-tmpfs | 3.20x | 2.70x | yes |
| 1,000 | none | pi-mem | 8.43x | 7.91x | yes |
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
- mine, nc-gatelog-sqlite-strict at 1,000 turns: 5.266 ms per fsync
- mine, pi-sqlite-strict at 1,000 turns: 5.329 ms per fsync
- mine, pi-jsonl-strict at 1,000 turns: 5.024 ms per fsync
