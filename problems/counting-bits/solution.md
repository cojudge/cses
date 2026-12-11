## Approach

Count the ones bit by bit instead of number by number. Looking at the numbers `0, 1, ..., n`, bit `b` follows a repeating pattern of `2^b` zeros then `2^b` ones, with period `2^(b+1)`. So among the first `m = n + 1` numbers, bit `b` is set `(m div 2^(b+1)) · 2^b + max(0, (m mod 2^(b+1)) − 2^b)` times. Summing over the 50 bit positions that matter for `n ≤ 10^15` gives the answer; the result exceeds 32 bits, so use 64-bit integers in typed languages.

## Complexity Analysis

- **Time Complexity:** O(log n)
- **Space Complexity:** O(1)

## Implementation

```python
import sys


def main():
    n = int(sys.stdin.buffer.read().split()[0])
    count = n + 1  # we look at the numbers 0..n (0 adds no ones)
    total = 0
    for bit in range(n.bit_length()):
        half = 1 << bit          # length of a run of zeros (and of ones)
        period = half << 1
        full_periods, rest = divmod(count, period)
        total += full_periods * half + max(0, rest - half)
    sys.stdout.write(f'{total}\n')


main()
```
