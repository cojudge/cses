## Approach

Maintain a difference array in a Fenwick tree: adding `u` on `[a, b]` becomes a point addition of `+u` at `a` and `-u` at `b+1`. The value at position `k` is its initial value plus the prefix sum of the difference array up to `k`, which accumulates exactly the range additions covering `k`. Totals can grow to about 2·10^14, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

// Fenwick tree supporting point values with prefix sums; here it stores
// the difference array of all range additions performed so far.
struct Fenwick {
    int n;
    vector<long long> bit;

    Fenwick(int n_) : n(n_), bit(n_ + 2, 0) {}

    void add(int idx, long long delta) {  // 1-based idx
        for (; idx <= n; idx += idx & -idx) bit[idx] += delta;
    }

    long long prefixSum(int idx) const {  // sum of positions 1..idx
        long long s = 0;
        for (; idx > 0; idx -= idx & -idx) s += bit[idx];
        return s;
    }

    // Add u to every position in [l, r] of the conceptual array.
    void rangeAdd(int l, int r, long long u) {
        add(l, u);
        if (r < n) add(r + 1, -u);
    }

    // The total added to position idx by all rangeAdd calls so far.
    long long pointQuery(int idx) const { return prefixSum(idx); }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    cin >> n >> q;
    vector<long long> x(n + 1);
    for (int i = 1; i <= n; i++) cin >> x[i];

    Fenwick diff(n);
    while (q--) {
        int type;
        cin >> type;
        if (type == 1) {
            int a, b;
            long long u;
            cin >> a >> b >> u;
            diff.rangeAdd(a, b, u);
        } else {
            int k;
            cin >> k;
            cout << x[k] + diff.pointQuery(k) << '\n';
        }
    }
}
```
