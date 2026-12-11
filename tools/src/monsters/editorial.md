## Approach

First run one breadth-first search started from all monsters at once; it gives for every cell the earliest time `monsterTime` at which some monster can stand there. If we enter a cell at time `t < monsterTime`, no monster can be there, and no monster can swap places with us either, so a route is safe exactly when this holds for every cell on it. Then run a BFS from `A` that only enters a neighbour when `myTime + 1 < monsterTime`; the first border cell it reaches (possibly `A` itself) gives an escape, and the stored moves rebuild the route. BFS routes are shortest, so the length never exceeds `n·m`.

## Complexity Analysis

- **Time Complexity:** O(n·m)
- **Space Complexity:** O(n·m)
