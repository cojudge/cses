## Approach

Use one big integer as a bitset: bit `s` is set when sum `s` is reachable, starting with just bit 0 (the empty subset). Adding a coin `c` gives `bits |= bits << c`: every old sum may stay or gain `c`. After all coins, list the set bits except bit 0. The total is at most 100 · 1000 = 10^5, so the bitset is small and each coin costs one shift.

## Complexity Analysis

- **Time Complexity:** O(n · S / w) where S = sum of the coins and w is the machine word size
- **Space Complexity:** O(S)
