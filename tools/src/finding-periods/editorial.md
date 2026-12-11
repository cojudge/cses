## Approach

A length `p` is a period exactly when the character `p` positions earlier always matches, which is the same as the prefix and suffix of length `n-p` being equal — that is, `n-p` is a border length of the whole string (with border `0` giving the trivial period `n`). Compute the prefix function `pi` in linear time; `pi[n-1]` is the longest border, and following `pi` links from it visits all borders from large to small, so `n` minus each border yields every period length in increasing order.

## Complexity Analysis

- **Time Complexity:** O(n) for the prefix function and the border walk
- **Space Complexity:** O(n)
