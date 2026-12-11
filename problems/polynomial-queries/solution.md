## Approach

An update adds an arithmetic progression `1, 2, 3, ...` to a range. Use a segment tree with lazy propagation whose tag is a progression `(first, step)` to be added to the node's positions from left to right. Tags compose by adding both components, because the sum of two progressions is a progression. Applying a tag to a node of length `len` increases its sum by `first·len + step·len(len−1)/2`. When pushing down, the left child receives `(first, step)` and the right child `(first + step·leftLength, step)`. A fully covered node `[l, r]` of the update `[a, b]` receives `(l − a + 1, 1)`. Sums reach about `10^15`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

// Lazy tag: add first, first + step, first + 2*step, ... to the node's positions (left to right).
struct Node {
    long long sum = 0, first = 0, step = 0;
};

int n;
vector<Node> tree;
vector<long long> initial;

void addProgression(int node, int lo, int hi, long long first, long long step) {
    long long len = hi - lo + 1;
    tree[node].sum += first * len + step * (len * (len - 1) / 2);
    tree[node].first += first;  // progressions add up term by term
    tree[node].step += step;
}

void pushDown(int node, int lo, int hi) {
    if (tree[node].first == 0 && tree[node].step == 0) return;
    int mid = (lo + hi) / 2;
    long long first = tree[node].first, step = tree[node].step;
    addProgression(2 * node, lo, mid, first, step);
    // the right child starts (mid - lo + 1) terms later
    addProgression(2 * node + 1, mid + 1, hi, first + step * (mid - lo + 1), step);
    tree[node].first = tree[node].step = 0;
}

void build(int node, int lo, int hi) {
    if (lo == hi) { tree[node].sum = initial[lo]; return; }
    int mid = (lo + hi) / 2;
    build(2 * node, lo, mid);
    build(2 * node + 1, mid + 1, hi);
    tree[node].sum = tree[2 * node].sum + tree[2 * node + 1].sum;
}

// Position i in [a, b] receives i - a + 1.
void update(int node, int lo, int hi, int a, int b) {
    if (b < lo || hi < a) return;
    if (a <= lo && hi <= b) {
        addProgression(node, lo, hi, lo - a + 1, 1);
        return;
    }
    pushDown(node, lo, hi);
    int mid = (lo + hi) / 2;
    update(2 * node, lo, mid, a, b);
    update(2 * node + 1, mid + 1, hi, a, b);
    tree[node].sum = tree[2 * node].sum + tree[2 * node + 1].sum;
}

long long query(int node, int lo, int hi, int a, int b) {
    if (b < lo || hi < a) return 0;
    if (a <= lo && hi <= b) return tree[node].sum;
    pushDown(node, lo, hi);
    int mid = (lo + hi) / 2;
    return query(2 * node, lo, mid, a, b) + query(2 * node + 1, mid + 1, hi, a, b);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int q;
    cin >> n >> q;
    initial.assign(n + 1, 0);
    for (int i = 1; i <= n; i++) cin >> initial[i];
    tree.assign(4 * n, Node());
    build(1, 1, n);
    while (q--) {
        int type, a, b;
        cin >> type >> a >> b;
        if (type == 1) update(1, 1, n, a, b);
        else cout << query(1, 1, n, a, b) << '\n';
    }
}
```
