## Approach

Keep the array in an iterative segment tree whose leaves hold the current values and whose internal nodes hold the sum of their segment. Replacing a position updates one leaf and recomputes the O(log n) ancestors; a range sum combines O(log n) disjoint segment-tree nodes. Sums need 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    cin >> n >> q;
    vector<long long> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];

    // Iterative segment tree over a power-of-two sized leaf array.
    // tree[i] holds the sum of the segment covered by node i.
    int size = 1;
    while (size < n) size <<= 1;
    vector<long long> tree(2 * size, 0);
    for (int i = 0; i < n; i++) tree[size + i] = a[i];
    for (int i = size - 1; i >= 1; i--) tree[i] = tree[2 * i] + tree[2 * i + 1];

    auto pointUpdate = [&](int pos, long long value) {
        int idx = size + pos;
        tree[idx] = value;
        for (idx >>= 1; idx >= 1; idx >>= 1) {
            tree[idx] = tree[2 * idx] + tree[2 * idx + 1];
            if (idx == 1) break;
        }
    };

    auto rangeSum = [&](int l, int r) {
        // inclusive l, r, 0-based; walk the two fringe paths
        long long res = 0;
        l += size;
        r += size;
        while (l <= r) {
            if (l % 2 == 1) res += tree[l++];
            if (r % 2 == 0) res += tree[r--];
            l >>= 1;
            r >>= 1;
        }
        return res;
    };

    while (q--) {
        int type;
        cin >> type;
        if (type == 1) {
            int k;
            long long u;
            cin >> k >> u;
            --k;
            pointUpdate(k, u);
        } else {
            int a_, b_;
            cin >> a_ >> b_;
            cout << rangeSum(a_ - 1, b_ - 1) << '\n';
        }
    }
}
```
