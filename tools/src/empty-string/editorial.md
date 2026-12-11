## Approach

Let `dp[l][r]` be the number of deletion sequences that empty the substring `s[l..r]`; odd lengths contribute `0` and the empty substring contributes `1`. In any complete deletion sequence the first character `s[l]` is removed together with a unique equal partner `s[k]` at odd distance, and everything between them must be deleted before that removal, while the part after `k` can be interleaved freely with the inside deletions and the pair deletion itself. If the inside needs `A` deletions and the outside `B`, there are `C(A+B+1, B)` ways to interleave the outside deletions, giving a recurrence over the partner `k` that is evaluated for increasing interval lengths.

## Complexity Analysis

- **Time Complexity:** O(n^3) interval/partner pairs, each O(1) with precomputed binomials
- **Space Complexity:** O(n^2)
