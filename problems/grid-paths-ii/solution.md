## Approach

The number of monotone paths between two squares is a binomial coefficient, evaluated with factorials up to `2n` and inverse factorials. Sort the traps by coordinate sum, so that any trap that can precede another on a monotone path comes earlier. For each trap in this order, the paths from the start to it that avoid all traps equal all paths to it minus, for each earlier reachable trap, the paths through that trap (its avoiding count times the paths from there on). Subtracting the analogous contributions of all traps from the total number of paths to `(n, n)` leaves exactly the paths avoiding every trap, modulo `1\,000\,000\,007`.

## Complexity Analysis

- **Time Complexity:** O(n) for the factorials and O(m^2) for the trap DP
- **Space Complexity:** O(n + m)

## Implementation

```python
import sys

MOD = 1_000_000_007


def main():
    data = sys.stdin.buffer.read().split()
    if len(data) < 2:
        return
    n, m = int(data[0]), int(data[1])
    traps = []
    idx = 2
    for _ in range(m):
        y, x = int(data[idx]), int(data[idx + 1])
        idx += 2
        traps.append((y, x))

    fact = [1] * (2 * n + 1)
    for i in range(1, 2 * n + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (2 * n + 1)
    if n:
        inv_fact[2 * n] = pow(fact[2 * n], MOD - 2, MOD)
        for i in range(2 * n, 0, -1):
            inv_fact[i - 1] = inv_fact[i] * i % MOD

    def paths_between(y1, x1, y2, x2):
        dy = y2 - y1
        dx = x2 - x1
        if dy < 0 or dx < 0:
            return 0
        return fact[dx + dy] * inv_fact[dy] % MOD * inv_fact[dx] % MOD

    # Sort traps by coordinate sum so that every trap that can lie on a
    # path to a later trap comes earlier. dp[i] counts paths from the
    # start to trap i avoiding all traps: all paths to it, minus those
    # routed through each earlier trap.
    traps.sort(key=lambda p: (p[0] + p[1], p[0]))
    dp = []
    for y, x in traps:
        ways = paths_between(1, 1, y, x)
        for (py, px), prev_ways in zip(traps, dp):
            ways = (ways - prev_ways * paths_between(py, px, y, x)) % MOD
        dp.append(ways)

    answer = paths_between(1, 1, n, n)
    for (py, px), prev_ways in zip(traps, dp):
        answer = (answer - prev_ways * paths_between(py, px, n, n)) % MOD

    sys.stdout.write(str(answer % MOD) + "\n")


main()
```
