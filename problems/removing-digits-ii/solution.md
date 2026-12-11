## Approach

Subtracting the largest digit present is optimal: the minimum-steps function is non-decreasing in the starting value, so at every step the best choice is the largest digit, leading to the smallest next number. Simulating that greedy process step by step is far too slow for `n` up to `10^18`, so it is accelerated by digit blocks. A helper `process(y, p, f)` repeatedly subtracts `max(f, largest digit of the p-digit block y)` until the block underflows (when `f > 0`) or reaches zero (when `f = 0`), returning the step count and the overshoot below zero. It decomposes by the block's leading digit: while that digit is fixed, the suffix is a smaller instance with floor digit `max(f, leading digit)`; when the suffix underflows by `over`, the leading digit drops by one and the suffix restarts at `10^(p-1) - over`. Memoising on `(y, p, f)` is effective because only suffixes of the original number and values `10^k - s` with `s <= 9` ever occur — a few hundred states for 19-digit inputs.

## Complexity Analysis

- **Time Complexity:** O(states · digits) with only a few hundred memoised states for n ≤ 10^18
- **Space Complexity:** O(states)

## Implementation

```python
import sys
from functools import lru_cache

sys.setrecursionlimit(10000)


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])

    # process(y, p, f): repeatedly subtract max(f, largest digit of
    # the p-digit block y) until the block underflows below zero
    # (when f > 0) or reaches exactly zero (when f == 0). Returns
    # (steps, overshoot), where overshoot is how far below zero the
    # block ended. Subtracting the largest digit present is optimal
    # for the original problem, which is process(n, digits, 0).
    #
    # Decompose by the leading digit of the block: while that digit
    # stays fixed, the suffix evolves as a smaller instance whose
    # floor digit is max(f, leading digit); when the suffix
    # underflows by `over`, the leading digit drops by one and the
    # suffix restarts at 10^(p-1) - over. Memoised states are few:
    # suffixes of the original number and values 10^k - s (s <= 9).
    @lru_cache(maxsize=None)
    def process(y, p, f):
        if p == 0:
            return (0, 0) if f == 0 else (1, f)
        if p == 1:
            steps = 0
            v = y
            while True:
                if v == 0 and f == 0:
                    return (steps, 0)
                v -= max(f, v)
                steps += 1
                if v < 0:
                    return (steps, -v)
        lead = 10 ** (p - 1)
        cur_digit = y // lead
        suffix = y % lead
        total = 0
        while True:
            eff = max(f, cur_digit)
            steps_sub, over = process(suffix, p - 1, eff)
            total += steps_sub
            if over == 0:
                return (total, 0)
            if cur_digit == 0:
                return (total, over)
            cur_digit -= 1
            suffix = lead - over

    answer = process(n, len(str(n)), 0)[0]
    sys.stdout.write(str(answer) + "\n")


main()
```
