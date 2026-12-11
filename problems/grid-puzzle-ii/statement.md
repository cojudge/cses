Given an `n × n` grid of coin counts, choose cells so that row `i` contains exactly `a[i]` chosen cells and column `j` exactly `b[j]`, maximizing the total number of coins in chosen cells. Print the maximum total and any optimal choice, or `-1` if impossible. (The sums of `a` and `b` are equal.)

**Input**

- The first line contains `n`.
- The second line contains `n` integers `a[1], ..., a[n]`.
- The third line contains `n` integers `b[1], ..., b[n]`.
- Then there are `n` lines with `n` integers `c[i][j]`: the coin counts.

**Output**

- If impossible, print only `-1`.
- Otherwise first print `k`, the maximum total number of coins, then `n` lines with `X` for chosen cells and `.` otherwise. If several optimal choices exist, print any of them.

**Constraints:**

- 1 ≤ n ≤ 50
- 0 ≤ a[i], b[j] ≤ n
- 0 ≤ c[i][j] ≤ 1000
