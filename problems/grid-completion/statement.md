You want to fill an `n × n` grid so that every row and every column contains exactly one letter `A` and exactly one letter `B`; all other squares stay empty, and a square holds at most one letter. Some letters are already placed. In how many ways can the grid be completed?

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains `n` characters: `.` for an empty square, `A` or `B` for a placed letter.

It is guaranteed that no row or column contains more than one `A` or more than one `B`.

**Output**

The number of completions modulo `10^9 + 7`.

**Constraints:**

- 2 ≤ n ≤ 500
