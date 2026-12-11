## Approach

Compress all values that can ever be a salary (the initial salaries and every update target) into ranks `1..m`. A Fenwick tree over these ranks stores how many employees currently have each salary. Changing a salary moves one count between two ranks; counting salaries in `[a, b]` binary-searches the ranks of the interval ends in the compressed coordinates and subtracts two Fenwick prefix sums.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n + q)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

struct Fenwick {
    int n;
    vector<int> bit;

    Fenwick(int n_) : n(n_), bit(n_ + 1, 0) {}

    void add(int idx, int delta) {  // 1-based
        for (; idx <= n; idx += idx & -idx) bit[idx] += delta;
    }

    int prefixSum(int idx) const {  // sum over positions 1..idx
        int s = 0;
        for (; idx > 0; idx -= idx & -idx) s += bit[idx];
        return s;
    }
};

struct Query {
    char type;  // '!' or '?'
    int x, y;
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    cin >> n >> q;
    vector<int> salary(n + 1);
    for (int i = 1; i <= n; i++) cin >> salary[i];

    vector<Query> queries(q);
    vector<int> coords;
    coords.reserve(n + q);
    for (int i = 1; i <= n; i++) coords.push_back(salary[i]);
    for (int i = 0; i < q; i++) {
        cin >> queries[i].type >> queries[i].x >> queries[i].y;
        if (queries[i].type == '!') coords.push_back(queries[i].y);
    }

    // Compress every salary that can ever occur. Query bounds a, b need not
    // be salaries themselves; they are handled by binary search below.
    sort(coords.begin(), coords.end());
    coords.erase(unique(coords.begin(), coords.end()), coords.end());
    auto compIdx = [&](int value) {
        return int(lower_bound(coords.begin(), coords.end(), value) - coords.begin()) + 1;
    };

    Fenwick ft((int)coords.size());
    for (int i = 1; i <= n; i++) ft.add(compIdx(salary[i]), 1);

    for (const Query &qu : queries) {
        if (qu.type == '!') {
            int k = qu.x, x = qu.y;
            if (salary[k] != x) {
                ft.add(compIdx(salary[k]), -1);
                ft.add(compIdx(x), 1);
                salary[k] = x;
            }
        } else {
            int a = qu.x, b = qu.y;
            int lo = int(lower_bound(coords.begin(), coords.end(), a) - coords.begin());      // first >= a
            int hi = int(upper_bound(coords.begin(), coords.end(), b) - coords.begin()) - 1;  // last <= b
            int ans = (lo > hi) ? 0 : ft.prefixSum(hi + 1) - ft.prefixSum(lo);
            cout << ans << '\n';
        }
    }
}
```
