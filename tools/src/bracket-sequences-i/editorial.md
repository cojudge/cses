## Approach

A balanced sequence must have even length `2k` with `k` opening and `k` closing brackets. Choosing the positions of the opening brackets gives `C(2k, k)` sequences, but only a fraction `1/(k+1)` of them never dip below zero in any prefix (the ballot / Catalan's triangle argument). So the answer is the Catalan number `C(2k, k)/(k+1)`, evaluated modulo `1_000_000_007` with precomputed factorials, inverse factorials, and one Fermat inverse. Odd lengths answer `0`.

## Complexity Analysis

- **Time Complexity:** O(n) for factorials up to n
- **Space Complexity:** O(n)
