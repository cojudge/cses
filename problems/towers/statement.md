You are given `n` cubes, in a fixed order, with sizes `k[1], ..., k[n]`. Process them one by one: each cube is either placed on top of an existing tower, provided that the cube currently at the top of that tower is strictly larger, or it starts a new tower. A cube is never moved after it is placed.

Find the minimum possible number of towers.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `k[1], ..., k[n]`.

**Output**

One integer: the minimum number of towers.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ k[i] ≤ 10^9
