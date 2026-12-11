## Approach

Write the unknown increasing weights through their gaps: with `d[k]` the positive gap before coin `k`, the left-minus-right stack difference equals a positive combination of the suffix balances `B[k] = #(left coins ≥ k) − #(right coins ≥ k)`, one term `d[k]·B[k]` per gap. Hence the left stack is certainly heavier exactly when every `B[k] ≥ 0` and some `B[k] > 0`, the right stack is certainly heavier exactly when every `B[k] ≤ 0` and some `B[k] < 0`, and otherwise a sufficiently large gap of the appropriate sign makes either outcome possible. Moving coin `c` to a stack adds `+1` (left) or `−1` (right) to the prefix `B[1..c]`, so a lazy segment tree storing the global minimum and maximum of `B` answers each move in O(log n).

## Complexity Analysis

- **Time Complexity:** O(n log n) for the n prefix updates
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

struct SegTree {
    int n;
    vector<int> mn, mx, lazy;
    explicit SegTree(int n_) : n(n_), mn(4 * max(1, n_) + 4, 0), mx(4 * max(1, n_) + 4, 0), lazy(4 * max(1, n_) + 4, 0) {}

    void apply(int v, int delta) {
        mn[v] += delta;
        mx[v] += delta;
        lazy[v] += delta;
    }
    void push(int v) {
        if (lazy[v] != 0) {
            apply(v << 1, lazy[v]);
            apply(v << 1 | 1, lazy[v]);
            lazy[v] = 0;
        }
    }
    void pull(int v) {
        mn[v] = min(mn[v << 1], mn[v << 1 | 1]);
        mx[v] = max(mx[v << 1], mx[v << 1 | 1]);
    }
    void update(int v, int l, int r, int ql, int qr, int delta) {
        if (qr < l || r < ql) return;
        if (ql <= l && r <= qr) {
            apply(v, delta);
            return;
        }
        push(v);
        int mid = (l + r) / 2;
        update(v << 1, l, mid, ql, qr, delta);
        update(v << 1 | 1, mid + 1, r, ql, qr, delta);
        pull(v);
    }
    void update(int l, int r, int delta) {
        if (l <= r && n > 0) update(1, 1, n, l, r, delta);
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    SegTree seg(n);

    // Balance[k] = (#left coins >= k) - (#right coins >= k).
    // Moving coin c to the left adds +1 to Balance[1..c], to the
    // right adds -1. The left-minus-right weight difference is a
    // positive combination of the Balance values (with the gaps
    // between consecutive coin weights as coefficients), so it is
    // certainly positive iff all balances are >= 0 and some is
    // positive, certainly negative iff all are <= 0 and some is
    // negative, and undetermined otherwise.
    for (int i = 0; i < n; ++i) {
        int c, s;
        cin >> c >> s;
        seg.update(1, c, s == 1 ? 1 : -1);
        char ans;
        if (seg.mn[1] >= 0 && seg.mx[1] > 0) ans = '>';
        else if (seg.mx[1] <= 0 && seg.mn[1] < 0) ans = '<';
        else ans = '?';
        cout << ans << '\n';
    }
    return 0;
}
```
