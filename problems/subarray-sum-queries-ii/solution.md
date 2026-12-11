## Approach

Build a segment tree where each node stores four values for its range: total sum, best prefix, best suffix and best subarray, all at least 0 since empty pieces are allowed. Two adjacent ranges `L`, `R` merge as: prefix = `max(L.prefix, L.sum + R.prefix)`, suffix = `max(R.suffix, R.sum + L.suffix)`, best = `max(L.best, R.best, L.suffix + R.prefix)`. A query collects the O(log n) nodes covering `[a, b]` and merges them in left-to-right order (the merge is not commutative); the answer is the best value of the result. Answers reach `2·10^14`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n + q log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

// All parts are clamped at 0 because the empty subarray is allowed.
struct Node {
    long long sum = 0, prefix = 0, suffix = 0, best = 0;
};

Node combine(const Node &l, const Node &r) {
    Node res;
    res.sum = l.sum + r.sum;
    res.prefix = max(l.prefix, l.sum + r.prefix);
    res.suffix = max(r.suffix, r.sum + l.suffix);
    res.best = max({l.best, r.best, l.suffix + r.prefix});
    return res;
}

int n;
vector<long long> x;
vector<Node> tree;

void build(int node, int lo, int hi) {
    if (lo == hi) {
        long long positive = max(0LL, x[lo]);
        tree[node] = {x[lo], positive, positive, positive};
        return;
    }
    int mid = (lo + hi) / 2;
    build(2 * node, lo, mid);
    build(2 * node + 1, mid + 1, hi);
    tree[node] = combine(tree[2 * node], tree[2 * node + 1]);
}

Node query(int node, int lo, int hi, int from, int to) {
    if (from <= lo && hi <= to) return tree[node];
    int mid = (lo + hi) / 2;
    if (to <= mid) return query(2 * node, lo, mid, from, to);
    if (from > mid) return query(2 * node + 1, mid + 1, hi, from, to);
    return combine(query(2 * node, lo, mid, from, to), query(2 * node + 1, mid + 1, hi, from, to));
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int q;
    cin >> n >> q;
    x.assign(n + 1, 0);
    for (int i = 1; i <= n; i++) cin >> x[i];
    tree.assign(4 * n, Node());
    build(1, 1, n);
    while (q--) {
        int a, b;
        cin >> a >> b;
        cout << query(1, 1, n, a, b).best << '\n';
    }
}
```
