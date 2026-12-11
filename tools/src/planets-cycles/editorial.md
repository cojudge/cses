## Approach

Starting from a planet you visit distinct planets until the first repeat, so the number of teleports equals the number of distinct planets reached: the length of the tail leading to a cycle plus the length of that cycle. Planets on a cycle have the cycle length as answer, and any other planet has its successor's answer plus one. Walk from each unprocessed planet, recording the walk, until you reach a planet whose answer is known or one already on the current walk (a new cycle). Assign the cycle length to the cycle part, then fill the tail backwards. Each planet is walked over once, and no recursion is needed.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)
