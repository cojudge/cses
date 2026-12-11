## Approach

Every rotation is a length-`n` substring of the doubled string `s + s`, but comparing all of them is quadratic. Booth's algorithm instead races two candidate starting positions `i` and `j` against each other, counting how far their rotations agree (`k`). When the rotations differ after `k` equal characters, the loser and the next `k` starting positions are all larger than the winner's counterpart, so a whole block of rotations is discarded in one step; this keeps the total work linear while still guaranteeing that the surviving candidate is the lexicographically smallest rotation.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)
