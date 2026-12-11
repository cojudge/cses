## Approach

Place the values `1, 2, …` one after another: if value `i` is not already at position `i`, reverse the subarray from `i` to its current position, which brings it into place and never disturbs the already sorted prefix. This uses at most one reversal per position, hence at most `n` reversals. The current sequence is maintained in an implicit treap (random priorities, split/merge by size, lazy reversal) with parent pointers, so the current index of any value and each interval reversal both cost logarithmic time.

## Complexity Analysis

- **Time Complexity:** O(n log n) expected for building the treap and performing the n placements, each a constant number of splits and merges
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

// Implicit treap over the current sequence, with lazy reversal and
// parent pointers so the current index of any value is available
// in logarithmic time.
struct Node {
    int val;
    int pr;
    int sz = 1;
    bool rev = false;
    int l = 0, r = 0, parent = 0;
};

vector<Node> pool;

int getSize(int t) { return t == 0 ? 0 : pool[t].sz; }
void upd(int t) {
    if (t) pool[t].sz = 1 + getSize(pool[t].l) + getSize(pool[t].r);
}

void push(int t) {
    if (t == 0 || !pool[t].rev) return;
    pool[t].rev = false;
    swap(pool[t].l, pool[t].r);
    if (pool[t].l) {
        pool[pool[t].l].rev ^= 1;
        pool[pool[t].l].parent = t;
    }
    if (pool[t].r) {
        pool[pool[t].r].rev ^= 1;
        pool[pool[t].r].parent = t;
    }
}

// Split first k nodes into l, the rest into r.
void split(int t, int k, int& l, int& r) {
    if (t == 0) {
        l = r = 0;
        return;
    }
    push(t);
    if (getSize(pool[t].l) >= k) {
        split(pool[t].l, k, l, pool[t].l);
        if (pool[t].l) pool[pool[t].l].parent = t;
        upd(t);
        r = t;
        pool[r].parent = 0;
        if (l) pool[l].parent = 0;
    } else {
        split(pool[t].r, k - getSize(pool[t].l) - 1, pool[t].r, r);
        if (pool[t].r) pool[pool[t].r].parent = t;
        upd(t);
        l = t;
        pool[l].parent = 0;
        if (r) pool[r].parent = 0;
    }
}

int merge_treap(int a, int b) {
    if (a == 0) {
        if (b) pool[b].parent = 0;
        return b;
    }
    if (b == 0) {
        pool[a].parent = 0;
        return a;
    }
    if (pool[a].pr < pool[b].pr) {
        push(a);
        pool[a].r = merge_treap(pool[a].r, b);
        if (pool[a].r) pool[pool[a].r].parent = a;
        upd(a);
        pool[a].parent = 0;
        return a;
    } else {
        push(b);
        pool[b].l = merge_treap(a, pool[b].l);
        if (pool[b].l) pool[pool[b].l].parent = b;
        upd(b);
        pool[b].parent = 0;
        return b;
    }
}

int find_index(int node) {
    vector<int> path;
    for (int cur = node; cur != 0; cur = pool[cur].parent) path.push_back(cur);
    for (int i = (int)path.size() - 1; i >= 0; --i) push(path[i]);
    int index = getSize(pool[node].l);
    for (int cur = node; pool[cur].parent != 0; cur = pool[cur].parent) {
        int par = pool[cur].parent;
        if (pool[par].r == cur) index += 1 + getSize(pool[par].l);
    }
    return index;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    vector<int> x(n);
    for (int i = 0; i < n; ++i) cin >> x[i];

    pool.reserve(n + 1);
    pool.push_back(Node());  // index 0 = null
    mt19937 rng(123456789u);
    vector<int> by_value(n + 1, 0);
    int root = 0;
    for (int v : x) {
        Node nd;
        nd.val = v;
        nd.pr = (int)rng();
        pool.push_back(nd);
        int id = (int)pool.size() - 1;
        by_value[v] = id;
        root = merge_treap(root, id);
    }

    vector<pair<int, int>> reversals;
    for (int value = 1; value <= n; ++value) {
        int pos = find_index(by_value[value]);
        if (pos == value - 1) continue;
        reversals.push_back({value, pos + 1});
        int left, rest, mid, right;
        split(root, value - 1, left, rest);
        split(rest, pos - (value - 1) + 1, mid, right);
        if (mid) pool[mid].rev ^= 1;
        root = merge_treap(left, merge_treap(mid, right));
    }

    cout << reversals.size() << '\n';
    for (auto& pr : reversals) {
        cout << pr.first << ' ' << pr.second << '\n';
    }
    return 0;
}
```
