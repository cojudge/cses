An `n × n` grid is given. Each cell is either empty (`.`) or contains a coin (`o`). In one move you choose a row or a column and remove all coins in it. Find the smallest possible number of moves after which no coins remain. If several optimal solutions exist, print any of them.

**Input**

- The first line contains `n`.
- Then there are `n` lines, each describing one row with `n` characters: `.` for an empty cell and `o` for a cell containing a coin.

**Output**

- First print `k`, the minimum number of moves.
- Then print `k` lines describing the moves. On each line print `1` followed by a row number, or `2` followed by a column number (rows and columns are numbered from `1`).

**Constraints:**

- 1 ≤ n ≤ 100
