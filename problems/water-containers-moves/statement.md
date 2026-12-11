Two containers have volumes `a` and `b`. Starting with both empty, a move fills a container, empties a container, or pours water from one container into the other until the source is empty or the destination is full. The goal is to have exactly `x` units of water in container A. Find a sequence of moves minimizing the **total amount of water moved** (each FILL or EMPTY counts the amount added or removed, each pour counts the amount poured), or report that it is impossible. If several optimal sequences exist, print any of them.

**Input**

- The only line contains `a`, `b`, and `x`.

**Output**

- If the goal is unreachable, print `-1`.
- Otherwise print `n m`, where `n` is the number of moves and `m` is the total amount of water moved. Then print the `n` moves, one per line: `FILL A`, `FILL B`, `EMPTY A`, `EMPTY B`, `MOVE A B`, or `MOVE B A`. Each move must transfer at least one unit of water.

**Constraints:**

- 1 ≤ a, b, x ≤ 1000
