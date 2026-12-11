## Approach

Let `d[i][j]` be the edit distance between the first `i` characters of `a` and the first `j` characters of `b`. Base cases: `d[i][0] = i` and `d[0][j] = j`. Otherwise consider the last characters: delete from `a` (`d[i-1][j] + 1`), insert into `a` (`d[i][j-1] + 1`), or match/replace (`d[i-1][j-1]` plus 1 if the characters differ). Take the minimum. The answer is `d[n][m]`; only the previous row is needed.

## Complexity Analysis

- **Time Complexity:** O(n · m)
- **Space Complexity:** O(m)
