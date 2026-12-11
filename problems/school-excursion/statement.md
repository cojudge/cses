`n` children each choose to visit one of two attractions: Korkeasaari or Linnanmäki. There are `m` wishes: each wish says two children want to visit the same attraction. Find all possible numbers of children who could visit Korkeasaari over all assignments consistent with every wish (connected groups of wishes must all pick the same attraction).

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains `a b`: children `a` and `b` want the same attraction.

**Output**

Print a string of length `n` whose character at position `i` (1-based) is `1` if exactly `i` children can visit Korkeasaari in some valid assignment, and `0` otherwise.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 0 ≤ m ≤ 10^5
- 1 ≤ a, b ≤ n
