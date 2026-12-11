## Approach

The last writable number `m` is the largest integer such that every digit `0`–`9` occurs at most `n` times in the writing of `1..m`. It is at most `10n`, since numbers ending in digit `1` alone press key `1` at least once every ten numbers. Occurrences of one digit in `1..m` are counted position by position: for each decimal place, split `m` into higher part, current digit and lower part, and add the full cycles of the place plus the partial cycle, with the usual special case that leading zeros are never written for digit `0`. Feasibility is monotone in `m`, so binary search over `[0, 10n]` finds the threshold; arbitrary-precision integers handle the `10n` bound at `n = 10^18`.

## Complexity Analysis

- **Time Complexity:** O(log(n) · digits^2) — about 64 feasibility checks, each counting 10 digits over at most 19 positions
- **Space Complexity:** O(1)

## Implementation

```python
import sys


def count_digit(m, d):
    """Occurrences of digit d in the decimal writing of 1..m."""
    if m <= 0:
        return 0
    count = 0
    factor = 1
    while factor <= m:
        higher = m // (factor * 10)
        cur = (m // factor) % 10
        lower = m % factor
        if d == 0:
            if higher:
                if cur == 0:
                    count += (higher - 1) * factor + lower + 1
                else:
                    count += higher * factor
        else:
            if cur > d:
                count += (higher + 1) * factor
            elif cur == d:
                count += higher * factor + lower + 1
            else:
                count += higher * factor
        factor *= 10
    return count


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])

    # Binary search the last writable number. It is at most 10n,
    # because the units digit 1 alone is pressed at least once every
    # ten numbers. Feasibility of m is checked digit by digit with
    # the standard per-position occurrence formula.
    lo, hi = 0, 10 * n
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if all(count_digit(mid, d) <= n for d in range(10)):
            lo = mid
        else:
            hi = mid - 1

    sys.stdout.write(str(lo) + "\n")


main()
```
