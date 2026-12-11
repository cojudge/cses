## Approach

Store the array in a segment tree where each node holds the minimum of its segment. Replacing a value updates one leaf and recomputes the minimum on the path to the root; a range query takes the minimum of the O(log n) nodes that partition the interval. Unlike sums, the minimum operation is not invertible, so a Fenwick tree cannot replace the segment tree here.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

struct SegTree {
    int n;
    vector<int> mn;  // mn[v] = minimum in the segment of node v

    SegTree(const vector<int> &a) {
        n = (int)a.size();
        mn.assign(4 * n, 0);
        build(1, 0, n - 1, a);
    }

    void build(int v, int l, int r, const vector<int> &a) {
        if (l == r) {
            mn[v] = a[l];
            return;
        }
        int m = (l + r) / 2;
        build(2 * v, l, m, a);
        build(2 * v + 1, m + 1, r, a);
        mn[v] = min(mn[2 * v], mn[2 * v + 1]);
    }

    void pointUpdate(int pos, int value) { update(1, 0, n - 1, pos, value); }

    void update(int v, int l, int r, int pos, int value) {
        if (l == r) {
            mn[v] = value;
            return;
        }
        int m = (l + r) / 2;
        if (pos <= m) update(2 * v, l, m, pos, value);
        else update(2 * v + 1, m + 1, r, pos, value);
        mn[v] = min(mn[2 * v], mn[2 * v + 1]);
    }

    int rangeMin(int l, int r) { return query(1, 0, n - 1, l, r); }

    int query(int v, int l, int r, int ql, int qr) {
        if (qr < l || r < ql) return INT_MAX;
        if (ql <= l && r <= qr) return mn[v];
        int m = (l + r) / 2;
        return min(query(2 * v, l, m, ql, qr),
                   query(2 * v + 1, m + 1, r, ql, qr));
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    cin >> n >> q;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];

    SegTree seg(a);
    while (q--) {
        int type;
        cin >> type;
        if (type == 1) {
            int k, u;
            cin >> k >> u;
            seg.pointUpdate(k - 1, u);
        } else {
            int a_, b_;
            cin >> a_ >> b_;
            cout << seg.rangeMin(a_ - 1, b_ - 1) << '\n';
        }
    }
}
```
