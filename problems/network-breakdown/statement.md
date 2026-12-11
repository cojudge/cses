A network has `n` computers and `m` undirected connections between them. Connections break down one after another and are never repaired; each breakdown line refers to a connection that is still present. After every breakdown, calculate how many connected components the network has.

**Input**

- The first line contains `n`, `m` and `k`: the number of computers, connections and breakdowns.
- Then there are `m` lines describing the connections.
- Finally, there are `k` lines describing the breakdowns, each naming the two computers of the connection that breaks.

**Output**

After each breakdown, print the number of connected components, separated by spaces.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ k ≤ m
- 1 ≤ a, b ≤ n
