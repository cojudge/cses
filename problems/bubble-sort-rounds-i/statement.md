Bubble sort repeatedly scans the array from left to right, swapping any adjacent pair that is out of order (the left element is greater than the right one). Each such full scan is a *round*. Given the initial array, how many rounds does bubble sort need to finish sorting it (a round with no swaps is not counted)?

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print the number of rounds needed.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
