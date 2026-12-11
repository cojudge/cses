You are given `n` sticks with positive integer lengths. Making a cut splits one stick into two positive-integer-length pieces. After exactly `k` cuts there are `n + k` pieces. For each `k = 1, ..., m`, find the smallest possible value of (longest piece − shortest piece) over all ways to make exactly `k` cuts. It is guaranteed that `m` cuts are possible.

**Input**

- The first line contains `n` and `m`.
- The second line contains `n` integers `a1, ..., an`: the stick lengths.

**Output**

Print `m` integers: for each `k = 1, ..., m`, the minimum possible difference, separated by spaces.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ ai ≤ 10^9
