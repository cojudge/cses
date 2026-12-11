Bubble sort repeatedly scans the array from left to right, swapping any adjacent pair that is out of order (the left element is greater than the right one). Given the initial array and a number `k` of rounds, print the array after exactly `k` rounds (or fewer if it becomes sorted earlier).

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print the array after `k` bubble sort rounds.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 0 ≤ k ≤ 10^9
- 1 ≤ x[i] ≤ 10^9
