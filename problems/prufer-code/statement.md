A *Prüfer code* of a tree on nodes `1, ..., n` is a sequence of `n - 2` integers built as follows: while at least three nodes remain, remove the leaf with the smallest label and append the label of its only neighbor to the code.

Given a Prüfer code, reconstruct the original tree.

**Input**

- The first line contains `n`.
- The second line contains `n - 2` integers: the Prüfer code. Every value is between `1` and `n`.

**Output**

Print `n - 1` lines describing the edges of the tree. Each line has two integers `a b` meaning there is an edge between nodes `a` and `b`. The edges may be printed in any order.

**Constraints:**

- 3 ≤ n ≤ 2·10^5
- 1 ≤ a, b ≤ n in the code
