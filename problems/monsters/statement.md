You are in a labyrinth on an `n × m` grid together with some monsters. Each cell is floor (`.`), wall (`#`), your start (`A`) or a monster (`M`); there is exactly one `A`. Every time you take a step up, down, left or right, each monster may simultaneously take a step too (or stay). Nobody can enter walls or leave the grid.

You want to reach any cell on the border of the grid without ever being in the same cell as a monster. Your plan must succeed no matter how the monsters move, even if they know your whole route in advance.

**Input**

- The first line contains `n` and `m`.
- Then `n` lines follow, each with `m` characters from `.`, `#`, `A`, `M`.

**Output**

Print `YES` if you can escape, otherwise `NO`.

If you can escape, also print the length of your route and, on the next line, the route as a string of `L`, `R`, `U`, `D`. The route may have any length up to `n·m`. If there are several answers, print any of them.

**Constraints:**

- 1 ≤ n, m ≤ 1000
