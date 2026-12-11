## Approach

The row and column coordinates move independently, each bouncing with period `2(size−1)`: after `s` steps the reduced phase `s mod 2(size−1)` gives the position directly. A direction change occurs exactly at steps where the ball is at a row or column border, which per coordinate happen twice per period; counting those hits over `k` steps is a division plus a remainder check. A corner step hits both borders at once but is a single direction change, so subtract the corner steps, counted by the Chinese remainder theorem over the four combinations of border phases modulo `lcm(2(n−1), 2(m−1))`.

## Complexity Analysis

- **Time Complexity:** O(log min(n, m)) per test case for the gcd
- **Space Complexity:** O(1)

## Implementation

```python
import sys
from math import gcd


def bounce_pos(size, steps):
    """1-based position after `steps` steps bouncing in [1, size]."""
    period = 2 * (size - 1)
    r = steps % period
    return r + 1 if r < size else 2 * size - 1 - r


def border_hits(size, steps):
    """Steps in 1..steps at a border (position 1 or size)."""
    if steps <= 0:
        return 0
    period = 2 * (size - 1)
    full, rem = divmod(steps, period)
    count = 2 * full
    if rem >= size - 1:
        count += 1
    return count


def corner_steps(n, m, k):
    """Steps in 1..k at a corner (both coordinates at a border)."""
    if k <= 0:
        return 0
    period_n, period_m = 2 * (n - 1), 2 * (m - 1)
    g = gcd(period_n, period_m)
    both = period_n // g * period_m
    total = 0
    for a in (0, n - 1):
        for b in (0, m - 1):
            if (b - a) % g:
                continue
            # Smallest s >= 0 with s == a (mod period_n), s == b (mod period_m).
            pn_red, pm_red = period_n // g, period_m // g
            inv = pow(pn_red, -1, pm_red)
            t = ((b - a) // g * inv) % pm_red
            s0 = a + period_n * t
            if s0 == 0:
                total += k // both
            elif s0 <= k:
                total += 1 + (k - s0) // both
    return total


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    t = int(data[0])
    out = []
    idx = 1
    for _ in range(t):
        n, m, k = int(data[idx]), int(data[idx + 1]), int(data[idx + 2])
        idx += 3
        row = bounce_pos(n, k)
        col = bounce_pos(m, k)
        # A direction change happens at every border hit of either
        # coordinate; a corner step hits both borders but flips the
        # direction once, so subtract the corner steps.
        changes = border_hits(n, k) + border_hits(m, k) - corner_steps(n, m, k)
        out.append(f"{row} {col} {changes}")
    sys.stdout.write("\n".join(out) + "\n")


main()
```
