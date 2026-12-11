## Approach

Count the complement: strings of length `n` that avoid the pattern, subtracted from all `26^n` strings. Avoidance is tracked with the KMP automaton of the pattern, whose state is the length of the longest pattern prefix that is a suffix of the string built so far; transitions for all 26 letters are precomputed from the prefix function by falling back along border links on a mismatch. A dynamic program over positions and states counts avoiding strings (transitions that would complete the pattern are dropped), and the answer is `26^n` minus the avoiding count, modulo `1000000007`. The fallback transitions matter for patterns with self-overlap, such as `ABABAB`.

## Complexity Analysis

- **Time Complexity:** O(n · m · 26)
- **Space Complexity:** O(m · 26)
