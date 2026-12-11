Consider paths in a 7×7 grid that start at the top-left square, end at the bottom-left square, and visit every square exactly once. Such a path makes exactly 48 moves.

A path is described by 48 characters: `D` (down), `U` (up), `L` (left) and `R` (right). In the given description some characters are known and the rest are `?`, meaning that move can be anything.

Count how many paths match the description.

**Input**

A single line with 48 characters, each one of `?`, `D`, `U`, `L` or `R`.

**Output**

The number of matching paths.

**Constraints:**

- The description always has length 48.
