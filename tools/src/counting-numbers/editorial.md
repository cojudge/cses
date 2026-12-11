## Approach

Count the good numbers up to a bound `X` with a digit DP, and answer `F(b) - F(a-1)`. The DP walks the digits of `X` keeping the position, the previous digit (`10` while only leading zeros have been placed), whether any nonzero digit has started the number, and whether the prefix is still tight against `X`. A digit equal to the previous started digit is forbidden; leading zeros do not count as digits, so numbers with fewer digits and `0` itself are handled correctly, and the memoised non-tight states make the count linear in the number of digits.

## Complexity Analysis

- **Time Complexity:** O(digits · 10 · 2) states with up to 10 transitions each, i.e. O(digits · 100) for at most 19 digits
- **Space Complexity:** O(digits · 10 · 2) memoised states
