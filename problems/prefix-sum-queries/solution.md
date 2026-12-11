## Approach

Use a segment tree whose nodes store two values for their range: the total sum and the best prefix sum (at least 0, because the empty prefix is allowed). A prefix of `L + R` either stays inside `L` or covers all of `L` and continues into `R`, so `prefix = max(L.prefix, L.sum + R.prefix)` and `sum = L.sum + R.sum`. A point update recomputes the nodes on one root path; a query combines the O(log n) nodes covering `[a, b]` from left to right (the combination is not commutative). Sums reach `2·10^14`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

struct Node {
    long long sum = 0, bestPrefix = 0;  // bestPrefix >= 0 because the empty prefix is allowed
};

Node combine(const Node &left, const Node &right) {
    return {left.sum + right.sum, max(left.bestPrefix, left.sum + right.bestPrefix)};
}

int n;
vector<Node> tree;

void update(int node, int lo, int hi, int pos, long long value) {
    if (lo == hi) { tree[node] = {value, max(0LL, value)}; return; }
    int mid = (lo + hi) / 2;
    if (pos <= mid) update(2 * node, lo, mid, pos, value);
    else update(2 * node + 1, mid + 1, hi, pos, value);
    tree[node] = combine(tree[2 * node], tree[2 * node + 1]);
}

Node query(int node, int lo, int hi, int from, int to) {
    if (from <= lo && hi <= to) return tree[node];
    int mid = (lo + hi) / 2;
    if (to <= mid) return query(2 * node, lo, mid, from, to);
    if (from > mid) return query(2 * node + 1, mid + 1, hi, from, to);
    // the order matters: left part first, then right part
    return combine(query(2 * node, lo, mid, from, to), query(2 * node + 1, mid + 1, hi, from, to));
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int q;
    cin >> n >> q;
    tree.assign(4 * n, Node());
    for (int i = 1; i <= n; i++) {
        long long v;
        cin >> v;
        update(1, 1, n, i, v);
    }
    while (q--) {
        int type;
        long long a, b;
        cin >> type >> a >> b;
        if (type == 1) update(1, 1, n, a, b);
        else cout << query(1, 1, n, a, b).bestPrefix << '\n';
    }
}
```
