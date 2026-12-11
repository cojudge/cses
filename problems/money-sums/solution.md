## Approach

Use one big integer as a bitset: bit `s` is set when sum `s` is reachable, starting with just bit 0 (the empty subset). Adding a coin `c` gives `bits |= bits << c`: every old sum may stay or gain `c`. After all coins, list the set bits except bit 0. The total is at most 100 · 1000 = 10^5, so the bitset is small and each coin costs one shift.

## Complexity Analysis

- **Time Complexity:** O(n · S / w) where S = sum of the coins and w is the machine word size
- **Space Complexity:** O(S)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    coins = [int(v) for v in data[1:n + 1]]

    reachable = 1  # bit s is set when sum s can be formed; bit 0 = empty subset
    for coin in coins:
        reachable |= reachable << coin

    total = sum(coins)
    sums = [s for s in range(1, total + 1) if (reachable >> s) & 1]
    sys.stdout.write(f"{len(sums)}\n{' '.join(map(str, sums))}\n")


main()
```
