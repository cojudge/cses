## Approach

Use a segment tree with lazy propagation where each node stores its range sum and a pending operation of the form "set every value to `v` (optional), then add `d`". This form is closed under composition: a new assignment replaces the whole pending operation (clearing the addition), while a new addition only increases `d`. Applying an operation to a node updates its sum directly (`v·len` for an assignment, `+ d·len` for an addition), and pushing down passes the assignment first, then the addition, to both children. Forgetting to clear a pending addition when an assignment arrives is the typical bug. Sums reach about `10^16`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

// Lazy segment tree. Pending work of a node = "first set every value to assignValue (if
// hasAssign), then add addValue". Composing a new operation on top keeps that shape:
//  - new assignment: forget everything pending, remember only the assignment;
//  - new addition: increase addValue.
struct Node {
    long long sum = 0;
    bool hasAssign = false;
    long long assignValue = 0, addValue = 0;
};

int n;
vector<Node> tree;

void applyAssign(int node, int length, long long value) {
    tree[node].sum = value * length;
    tree[node].hasAssign = true;
    tree[node].assignValue = value;
    tree[node].addValue = 0;  // an assignment overrides earlier additions
}

void applyAdd(int node, int length, long long value) {
    tree[node].sum += value * length;
    tree[node].addValue += value;
}

void pushDown(int node, int lo, int hi) {
    int mid = (lo + hi) / 2;
    if (tree[node].hasAssign) {
        applyAssign(2 * node, mid - lo + 1, tree[node].assignValue);
        applyAssign(2 * node + 1, hi - mid, tree[node].assignValue);
        tree[node].hasAssign = false;
    }
    if (tree[node].addValue) {
        applyAdd(2 * node, mid - lo + 1, tree[node].addValue);
        applyAdd(2 * node + 1, hi - mid, tree[node].addValue);
        tree[node].addValue = 0;
    }
}

void modify(int node, int lo, int hi, int from, int to, long long value, bool isAssign) {
    if (to < lo || hi < from) return;
    if (from <= lo && hi <= to) {
        if (isAssign) applyAssign(node, hi - lo + 1, value);
        else applyAdd(node, hi - lo + 1, value);
        return;
    }
    pushDown(node, lo, hi);
    int mid = (lo + hi) / 2;
    modify(2 * node, lo, mid, from, to, value, isAssign);
    modify(2 * node + 1, mid + 1, hi, from, to, value, isAssign);
    tree[node].sum = tree[2 * node].sum + tree[2 * node + 1].sum;
}

long long rangeSum(int node, int lo, int hi, int from, int to) {
    if (to < lo || hi < from) return 0;
    if (from <= lo && hi <= to) return tree[node].sum;
    pushDown(node, lo, hi);
    int mid = (lo + hi) / 2;
    return rangeSum(2 * node, lo, mid, from, to) + rangeSum(2 * node + 1, mid + 1, hi, from, to);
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
        modify(1, 1, n, i, i, v, true);
    }
    while (q--) {
        int type, a, b;
        cin >> type >> a >> b;
        if (type == 3) {
            cout << rangeSum(1, 1, n, a, b) << '\n';
        } else {
            long long x;
            cin >> x;
            modify(1, 1, n, a, b, x, type == 2);
        }
    }
}
```
