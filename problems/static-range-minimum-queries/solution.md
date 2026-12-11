## Approach

Build a sparse table where entry `st[k][i]` stores the minimum of the block of length `2^k` starting at `i`; each level combines two blocks from the previous level. Any interval `[a, b]` of length `len` is covered by two overlapping blocks of length `2^floor(log2(len))`, one starting at `a` and one ending at `b`. Overlap is safe for a minimum, so each query is answered by comparing just those two table entries.

## Complexity Analysis

- **Time Complexity:** O(n log n + q)
- **Space Complexity:** O(n log n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    cin >> n >> q;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];

    // Sparse table: st[k][i] is the minimum of a[i .. i + 2^k - 1].
    int levels = 1;
    while ((1 << levels) <= n) levels++;
    vector<vector<int>> st(levels, vector<int>(n));
    st[0] = a;
    for (int k = 1; k < levels; k++) {
        int len = 1 << k, half = len >> 1;
        for (int i = 0; i + len <= n; i++) {
            st[k][i] = min(st[k - 1][i], st[k - 1][i + half]);
        }
    }

    // floor(log2) for every possible interval length
    vector<int> lg(n + 1);
    lg[1] = 0;
    for (int i = 2; i <= n; i++) lg[i] = lg[i / 2] + 1;

    while (q--) {
        int a_, b_;
        cin >> a_ >> b_;
        --a_; --b_;  // to 0-based indices, interval is now inclusive
        int len = b_ - a_ + 1;
        int k = lg[len];
        // Two overlapping blocks of length 2^k cover [a_, b_]; overlapping
        // is harmless because queries ask for a minimum (idempotent).
        int ans = min(st[k][a_], st[k][b_ - (1 << k) + 1]);
        cout << ans << '\n';
    }
}
```
