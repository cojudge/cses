## Approach

Let `ways[i]` be the number of ways to build the first `i` characters, with `ways[0] = 1`. For every position `i` and every dictionary word `w` with `s[i..i+|w|) = w`, add `ways[i]` to `ways[i + |w|]`. To find all words starting at `i` quickly, store the dictionary in a trie and walk down it along `s[i], s[i+1], ...`; every node marked as a word end gives a transition, and the walk stops when the trie has no matching child. Each walk is at most `n` steps, so the DP costs O(n²) plus the trie construction. Counts grow exponentially (for example `a…a` with words `a`, `aa`), so reduce modulo `10^9+7`.

## Complexity Analysis

- **Time Complexity:** O(n² + total word length)
- **Space Complexity:** O(26 · total word length)
