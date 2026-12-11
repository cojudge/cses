## Approach

Trial division up to `sqrt(n)` would need a million divisions per candidate near `10^12`, so test primality with deterministic Miller-Rabin instead: write `m - 1 = d * 2^s` with `d` odd and check the strong probable-prime condition for the first twelve prime bases. That base set is exact for all numbers below `318,665,857,834,031,151,167,461`, far beyond anything reachable here, and Python's three-argument `pow` performs each modular exponentiation in C. Starting from `n + 1` and stepping over even candidates (above `2`), the first prime found is the answer, since prime gaps near `10^12` are only a few hundred.

## Complexity Analysis

- **Time Complexity:** O(g log^3 n) modular multiplications per test case, where g is the (small) prime gap searched
- **Space Complexity:** O(1)
