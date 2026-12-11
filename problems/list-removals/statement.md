A list initially contains `n` integers `x[1], ..., x[n]`. Then `n` removals happen one after another. Removal `i` deletes the element currently at position `p[i]` in the list, where positions are counted from the left starting at `1` in the *current* list (so after each removal the remaining elements shift together).

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- The third line contains `n` integers `p[1], ..., p[n]`.

**Output**

The removed elements in the order they are removed, separated by spaces.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
- 1 ≤ p[i] ≤ n - i + 1
