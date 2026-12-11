## Approach

Subtracting the largest digit present is optimal: the minimum-steps function is non-decreasing in the starting value, so at every step the best choice is the largest digit, leading to the smallest next number. Simulating that greedy process step by step is far too slow for `n` up to `10^18`, so it is accelerated by digit blocks. A helper `process(y, p, f)` repeatedly subtracts `max(f, largest digit of the p-digit block y)` until the block underflows (when `f > 0`) or reaches zero (when `f = 0`), returning the step count and the overshoot below zero. It decomposes by the block's leading digit: while that digit is fixed, the suffix is a smaller instance with floor digit `max(f, leading digit)`; when the suffix underflows by `over`, the leading digit drops by one and the suffix restarts at `10^(p-1) - over`. Memoising on `(y, p, f)` is effective because only suffixes of the original number and values `10^k - s` with `s <= 9` ever occur — a few hundred states for 19-digit inputs.

## Complexity Analysis

- **Time Complexity:** O(states · digits) with only a few hundred memoised states for n ≤ 10^18
- **Space Complexity:** O(states)
