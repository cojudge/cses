## Approach

There is no beautiful permutation for `n = 2` or `n = 3` (every permutation has adjacent consecutive values), and one exists for every other `n`. Build the lexicographically smallest one greedily: repeatedly take the smallest unused number that does not differ by 1 from the previous number, maintained with a disjoint-set "next free" structure. This greedy walk produces blocks of five consecutive same-parity numbers and either completes the permutation — which happens exactly for `n % 5` in `{0, 1}` (and `n = 1`) — or gets stuck at the very end with only neighbours of the last number remaining. For `n % 5 = 2` the last two greedy entries are swapped and the final remaining number appended; for `n % 5 = 3` the last three are rotated and the remaining number appended; for `n % 5 = 4` the two remaining numbers are placed before the last two greedy entries. Each repair keeps adjacent differences different from 1 and only touches the constant-size tail, so the result is lexicographically minimal.

## Complexity Analysis

- **Time Complexity:** O(n α(n)) for the greedy walk with the disjoint-set structure
- **Space Complexity:** O(n)
