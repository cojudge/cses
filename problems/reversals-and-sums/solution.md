## Approach

Keep the array in an implicit treap: a randomised balanced binary tree whose in-order traversal is the array, where positions are given by subtree sizes rather than stored keys. Every node stores its subtree size and subtree sum and a lazy "reversed" flag. For an operation on `[a, b]`, split the treap into the first `a − 1` elements, the next `b − a + 1` elements and the rest. The middle tree is exactly the range: either read its sum, or toggle its reversed flag. Then merge the three parts back. The flag is pushed down (swap the children and toggle the flag of both children) before a node's children are visited. Splits and merges take O(log n) expected time, and sums need 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n) expected
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

// Implicit treap: the in-order sequence of nodes is the array. Each node stores its subtree
// size and sum, plus a lazy flag meaning "the children of this subtree should be swapped".
struct Node {
    int left = 0, right = 0, size = 0;
    unsigned priority = 0;
    long long value = 0, sum = 0;
    bool reversed = false;
};
vector<Node> t;

void pull(int v) {
    t[v].size = 1 + t[t[v].left].size + t[t[v].right].size;
    t[v].sum = t[v].value + t[t[v].left].sum + t[t[v].right].sum;
}

void push(int v) {
    if (v && t[v].reversed) {
        swap(t[v].left, t[v].right);
        t[t[v].left].reversed ^= true;   // node 0 is a dummy, toggling it is harmless
        t[t[v].right].reversed ^= true;
        t[v].reversed = false;
    }
}

// Split v into the first k elements and the rest.
pair<int, int> split(int v, int k) {
    if (!v) return {0, 0};
    push(v);
    if (t[t[v].left].size < k) {
        auto [a, b] = split(t[v].right, k - t[t[v].left].size - 1);
        t[v].right = a;
        pull(v);
        return {v, b};
    }
    auto [a, b] = split(t[v].left, k);
    t[v].left = b;
    pull(v);
    return {a, v};
}

int merge(int a, int b) {
    if (!a || !b) return a ? a : b;
    if (t[a].priority > t[b].priority) {
        push(a);
        t[a].right = merge(t[a].right, b);
        pull(a);
        return a;
    }
    push(b);
    t[b].left = merge(a, t[b].left);
    pull(b);
    return b;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    mt19937 rng(2074);
    t.assign(n + 1, Node());
    t[0].reversed = false;
    int root = 0;
    for (int i = 1; i <= n; i++) {
        cin >> t[i].value;
        t[i].priority = rng();
        t[i].size = 1;
        t[i].sum = t[i].value;
        root = merge(root, i);  // append at the end
    }
    while (m--) {
        int type, a, b;
        cin >> type >> a >> b;
        auto [left, rest] = split(root, a - 1);
        auto [middle, right] = split(rest, b - a + 1);  // middle = positions a..b
        if (type == 1) t[middle].reversed ^= true;
        else cout << t[middle].sum << '\n';
        root = merge(merge(left, middle), right);
    }
}
```
