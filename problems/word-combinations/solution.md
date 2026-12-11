## Approach

Let `ways[i]` be the number of ways to build the first `i` characters, with `ways[0] = 1`. For every position `i` and every dictionary word `w` with `s[i..i+|w|) = w`, add `ways[i]` to `ways[i + |w|]`. To find all words starting at `i` quickly, store the dictionary in a trie and walk down it along `s[i], s[i+1], ...`; every node marked as a word end gives a transition, and the walk stops when the trie has no matching child. Each walk is at most `n` steps, so the DP costs O(n²) plus the trie construction. Counts grow exponentially (for example `a…a` with words `a`, `aa`), so reduce modulo `10^9+7`.

## Complexity Analysis

- **Time Complexity:** O(n² + total word length)
- **Space Complexity:** O(26 · total word length)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

const long long MOD = 1'000'000'007;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string s;
    int k;
    cin >> s >> k;
    int n = s.size();

    // Trie of all words (words longer than s can never match, so skip them).
    vector<array<int, 26>> child(1);
    child[0].fill(0);
    vector<bool> isWord(1, false);
    for (int i = 0; i < k; i++) {
        string w;
        cin >> w;
        if ((int)w.size() > n) continue;
        int node = 0;
        for (char ch : w) {
            int c = ch - 'a';
            if (!child[node][c]) {
                child[node][c] = child.size();
                child.emplace_back();
                child.back().fill(0);
                isWord.push_back(false);
            }
            node = child[node][c];
        }
        isWord[node] = true;
    }

    // ways[i] = number of ways to build s[0..i). From each reachable i, walk the trie along s.
    vector<long long> ways(n + 1, 0);
    ways[0] = 1;
    for (int i = 0; i < n; i++) {
        if (!ways[i]) continue;
        int node = 0;
        for (int j = i; j < n; j++) {
            node = child[node][s[j] - 'a'];
            if (!node) break;                         // no word continues with s[i..j]
            if (isWord[node]) ways[j + 1] = (ways[j + 1] + ways[i]) % MOD;
        }
    }
    cout << ways[n] << '\n';
}
```
