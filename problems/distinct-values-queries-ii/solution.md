## Approach

For every position keep `nextSame[i]`, the next position holding the same value (or `n + 1`). The range `[a, b]` contains a repeated value exactly when some `i` in it has `nextSame[i] ≤ b`, so the answer is `YES` iff the minimum of `nextSame[a..b]` exceeds `b`; a segment tree answers this in O(log n). For updates, store for every value the sorted set of its positions. Changing `x[k]` removes `k` from the old value's set (its predecessor must now point to `k`'s old successor) and inserts it into the new value's set (`k` points to its new successor, and the new predecessor points to `k`). That is at most three point updates. Forgetting to repair the old predecessor is the classic bug.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

// nextSame[i] = next position with the same value as position i (n + 1 if none).
// The range [a, b] has all values distinct iff min(nextSame[a..b]) > b.
int n;
vector<int> tree;  // min segment tree over nextSame

void assign(int node, int lo, int hi, int pos, int value) {
    if (lo == hi) { tree[node] = value; return; }
    int mid = (lo + hi) / 2;
    if (pos <= mid) assign(2 * node, lo, mid, pos, value);
    else assign(2 * node + 1, mid + 1, hi, pos, value);
    tree[node] = min(tree[2 * node], tree[2 * node + 1]);
}

int rangeMin(int node, int lo, int hi, int from, int to) {
    if (to < lo || hi < from) return INT_MAX;
    if (from <= lo && hi <= to) return tree[node];
    int mid = (lo + hi) / 2;
    return min(rangeMin(2 * node, lo, mid, from, to), rangeMin(2 * node + 1, mid + 1, hi, from, to));
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int q;
    cin >> n >> q;
    vector<int> x(n + 1);
    map<int, set<int>> positions;  // value -> sorted positions holding it
    for (int i = 1; i <= n; i++) {
        cin >> x[i];
        positions[x[i]].insert(i);
    }
    tree.assign(4 * n, INT_MAX);
    for (auto &[value, where] : positions)
        for (auto it = where.begin(); it != where.end(); ++it)
            assign(1, 1, n, *it, next(it) == where.end() ? n + 1 : *next(it));

    while (q--) {
        int type, a, b;
        cin >> type >> a >> b;
        if (type == 2) {
            cout << (rangeMin(1, 1, n, a, b) > b ? "YES" : "NO") << '\n';
            continue;
        }
        if (x[a] == b) continue;
        // Remove position a from its old value: its predecessor now points to its successor.
        set<int> &old = positions[x[a]];
        auto it = old.find(a);
        int after = next(it) == old.end() ? n + 1 : *next(it);
        if (it != old.begin()) assign(1, 1, n, *prev(it), after);
        old.erase(it);
        // Insert position a into the new value's set.
        x[a] = b;
        set<int> &cur = positions[b];
        auto ins = cur.insert(a).first;
        assign(1, 1, n, a, next(ins) == cur.end() ? n + 1 : *next(ins));
        if (ins != cur.begin()) assign(1, 1, n, *prev(ins), a);
    }
}
```
