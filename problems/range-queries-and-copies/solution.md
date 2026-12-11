## Approach

Copying an array explicitly costs O(n) per copy, too slow. Use a persistent segment tree instead: nodes are never changed after creation, and every array is represented only by the index of its root. A copy appends the same root to the list in O(1). A point update builds new nodes along the path from the root to the leaf (O(log n) of them), reusing all untouched subtrees, and stores the new root for that array only, so other arrays sharing the old nodes are unaffected. Range sums are ordinary segment tree queries from the array's root. The total number of nodes is O(n + q log n), and sums need 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n + q log n)
- **Space Complexity:** O(n + q log n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

// Persistent segment tree: nodes are never modified after creation, so several arrays
// (versions) can share them. Each array is just the index of its root node.
struct Node {
    int left = 0, right = 0;
    long long sum = 0;
};
vector<Node> nodes;

int newNode(int left, int right, long long sum) {
    nodes.push_back({left, right, sum});
    return (int)nodes.size() - 1;
}

int build(const vector<long long> &values, int lo, int hi) {
    if (lo == hi) return newNode(0, 0, values[lo]);
    int mid = (lo + hi) / 2;
    int l = build(values, lo, mid), r = build(values, mid + 1, hi);
    return newNode(l, r, nodes[l].sum + nodes[r].sum);
}

// Returns the root of a new version equal to `root` except position pos = value.
int setValue(int root, int lo, int hi, int pos, long long value) {
    if (lo == hi) return newNode(0, 0, value);
    int mid = (lo + hi) / 2;
    int l = nodes[root].left, r = nodes[root].right;
    if (pos <= mid) l = setValue(l, lo, mid, pos, value);
    else r = setValue(r, mid + 1, hi, pos, value);
    return newNode(l, r, nodes[l].sum + nodes[r].sum);  // only the path is copied
}

long long rangeSum(int root, int lo, int hi, int a, int b) {
    if (b < lo || hi < a) return 0;
    if (a <= lo && hi <= b) return nodes[root].sum;
    int mid = (lo + hi) / 2;
    return rangeSum(nodes[root].left, lo, mid, a, b) + rangeSum(nodes[root].right, mid + 1, hi, a, b);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<long long> values(n + 1);
    for (int i = 1; i <= n; i++) cin >> values[i];
    nodes.reserve(2 * n + 20 * q + 10);
    nodes.push_back(Node());  // index 0 is unused
    vector<int> root = {0, build(values, 1, n)};  // root[k] for array k (1-based)
    while (q--) {
        int type, k;
        cin >> type >> k;
        if (type == 1) {
            int a;
            long long x;
            cin >> a >> x;
            root[k] = setValue(root[k], 1, n, a, x);
        } else if (type == 2) {
            int a, b;
            cin >> a >> b;
            cout << rangeSum(root[k], 1, n, a, b) << '\n';
        } else {
            root.push_back(root[k]);  // a copy costs O(1): share the whole tree
        }
    }
}
```
