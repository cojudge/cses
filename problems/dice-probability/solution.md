## Approach

Run a dynamic program over the throws: `dp[s]` is the probability that the throws made so far sum to `s`. One more throw spreads each probability equally over the six sums `s+1` through `s+6`. After `n` throws, add the probabilities for sums between `a` and `b` and print the result rounded to six decimal places.

## Complexity Analysis

- **Time Complexity:** O(n^2) (there are O(n) reachable sums per throw, each with 6 transitions)
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    if len(data) < 3:
        return
    n, a, b = (int(x) for x in data[:3])

    # dp[s] = probability that the throws so far sum to s.
    dp = [0.0] * (6 * n + 1)
    dp[0] = 1.0
    for _ in range(n):
        ndp = [0.0] * (6 * n + 1)
        for s, p in enumerate(dp):
            if p:
                share = p / 6.0
                for d in range(1, 7):
                    ndp[s + d] += share
        dp = ndp

    prob = sum(dp[a:b + 1])
    sys.stdout.write(f"{prob:.6f}\n")


main()
```
