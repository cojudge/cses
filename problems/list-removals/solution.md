## Approach

Keep a Fenwick tree over the original positions containing `1` for each element still present. The element to remove is the one whose rank among the present elements equals the given position `p[i]`; a binary-lifting search finds the smallest index whose prefix sum reaches `p[i]`. Print that element and change its entry to `0`.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

struct Fenwick {
    int n;
    vector<int> bit;  // 1 while the element is still in the list, 0 after removal

    Fenwick(int n_) : n(n_), bit(n_ + 1, 0) {
        for (int i = 1; i <= n; i++) {
            bit[i] += 1;
            int j = i + (i & -i);
            if (j <= n) bit[j] += bit[i];
        }
    }

    void add(int idx, int delta) {  // 1-based
        for (; idx <= n; idx += idx & -idx) bit[idx] += delta;
    }

    // Smallest index whose prefix sum is at least k (k >= 1).
    int findKth(int k) const {
        int idx = 0;
        int step = 1;
        while ((step << 1) <= n) step <<= 1;  // largest power of two <= n
        for (; step > 0; step >>= 1) {
            int next = idx + step;
            if (next <= n && bit[next] < k) {
                idx = next;
                k -= bit[next];
            }
        }
        return idx + 1;
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    vector<int> x(n + 1);
    for (int i = 1; i <= n; i++) cin >> x[i];

    Fenwick ft(n);
    for (int i = 0; i < n; i++) {
        int p;
        cin >> p;
        int pos = ft.findKth(p);  // p-th element that is still present
        cout << x[pos] << (i + 1 == n ? '\n' : ' ');
        ft.add(pos, -1);  // mark it removed
    }
}
```
