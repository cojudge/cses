A labyrinth is drawn on an `n × m` grid. Each cell is floor (`.`), wall (`#`), the start (`A`) or the end (`B`); there is exactly one `A` and exactly one `B`. You may step to the cell directly above, below, left or right, but never into a wall or outside the grid.

Find a shortest path from `A` to `B`.

**Input**

- The first line contains `n` and `m`: the number of rows and columns.
- Then `n` lines follow, each with `m` characters from `.`, `#`, `A`, `B`.

**Output**

Print `YES` if `B` can be reached from `A`, otherwise print `NO`.

If it can be reached, also print the length of a shortest path and, on the next line, the path itself as a string of the characters `L` (left), `R` (right), `U` (up) and `D` (down). If there are several shortest paths, print any of them.

**Constraints:**

- 1 ≤ n, m ≤ 1000
