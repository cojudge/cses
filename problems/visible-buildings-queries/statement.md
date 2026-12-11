There are `n` buildings in a row with heights `h[1], ..., h[n]`. Standing to the left of the row and looking right, you see a building if it is strictly taller than every building to its left.

Answer `q` queries: if only the buildings `a, a+1, ..., b` existed, how many of them would you see?

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `h[1], ..., h[n]`.
- Each of the next `q` lines contains two integers `a` and `b`.

**Output**

For each query, print the number of visible buildings.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ q ≤ 2·10^5
- 1 ≤ h[i] ≤ 10^9
- 1 ≤ a ≤ b ≤ n
