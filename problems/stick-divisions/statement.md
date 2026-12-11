A stick of length `x` must be divided into `n` pieces with given lengths `d[1], ..., d[n]` summing to `x`. Cutting a stick into two pieces costs the length of the stick being cut. What is the minimum total cost of all cuts needed to obtain exactly those pieces (cuts may be made in any order, at the division points)?

**Input**

- The first line contains `x` and `n`.
- The second line contains `n` integers `d[1], ..., d[n]`.

**Output**

Print the minimum total cost.

**Constraints:**

- 1 ≤ x ≤ 10^9
- 1 ≤ n ≤ 2·10^5
- the piece lengths sum to `x`
