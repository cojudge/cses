## Approach

A game is determined by the matching between the two players' cards together with the order of the turns: a permutation `sigma` of `1..n` (the second player's card matched to the first player's card `i`) and an ordering of the `n` turns, contributing a factor `n!`. If `sigma` has `a` excedances (`sigma[i] < i`), `b` deficiencies (`sigma[i] > i`) and `c = n-a-b` fixed points, the game ends with scores `a` and `b` (and `0` games exist when `a+b > n`). Choosing the `c` fixed values leaves a derangement of the remaining `a+b` elements with `a` excedances; by inclusion-exclusion over forced fixed points that count is `D = sum_k (-1)^(m-k) C(m, k) E(k, a)` with `m = a+b` and Eulerian numbers `E(k, a)` (permutations of `k` with `a` excedances, built by the recurrence `E(n,a) = (n-a)E(n-1,a-1) + (a+1)E(n-1,a)`). Building the Eulerian rows once up to the largest `m` and accumulating each query's inclusion-exclusion terms on the fly answers all test cases modulo `1\,000\,000\,007`.

## Complexity Analysis

- **Time Complexity:** O(max_n^2) to build the Eulerian triangle plus O(max_m · t) accumulation terms
- **Space Complexity:** O(max_n) for factorials and two Eulerian rows (plus O(t) answers)
