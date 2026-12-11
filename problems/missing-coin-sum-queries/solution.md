## Approach

For a fixed set of coins, sort them: if every sum `0..s` is payable and the next coin `c` satisfies `c ≤ s + 1`, then every sum `0..s + c` is payable; otherwise `s + 1` is the answer. Doing this per query costs O(n log n). Group the coins by bit length (group `g` holds values in `[2^g, 2^(g+1))`) and process groups in increasing order. If the smallest coin `m` of group `g` in the range satisfies `m ≤ s + 1`, then `s ≥ 2^g − 1`. After adding `m`, `s ≥ 2^(g+1) − 1`, so every other coin of the group (each below `2^(g+1)`) can also be added, and the whole group's sum is added at once. If `m > s + 1`, all remaining coins are too large and the answer is `s + 1`. Each query therefore needs, for 30 groups, a range minimum and a range sum over that group's coins inside `[a, b]`. Keep each group's coin positions sorted with prefix sums and a minimum structure.

## Complexity Analysis

- **Time Complexity:** O(n log n + q · 30 · log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

const int GROUPS = 30;  // group g holds values in [2^g, 2^(g+1)); values <= 10^9 < 2^30

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    // For each group: positions of its coins (increasing), prefix sums of their values, and
    // an iterative min segment tree over its coins.
    vector<vector<int>> where(GROUPS);
    vector<vector<long long>> prefix(GROUPS, vector<long long>(1, 0));
    vector<vector<int>> coinValue(GROUPS);
    for (int i = 1; i <= n; i++) {
        long long x;
        cin >> x;
        int g = 63 - __builtin_clzll(x);
        where[g].push_back(i);
        coinValue[g].push_back(x);
        prefix[g].push_back(prefix[g].back() + x);
    }
    vector<vector<int>> minTree(GROUPS);
    for (int g = 0; g < GROUPS; g++) {
        int m = coinValue[g].size();
        minTree[g].assign(2 * m, INT_MAX);
        for (int i = 0; i < m; i++) minTree[g][m + i] = coinValue[g][i];
        for (int i = m - 1; i >= 1; i--) minTree[g][i] = min(minTree[g][2 * i], minTree[g][2 * i + 1]);
    }
    auto rangeMin = [&](int g, int l, int r) {  // minimum of coins l..r-1 of group g
        int m = coinValue[g].size(), res = INT_MAX;
        for (l += m, r += m; l < r; l >>= 1, r >>= 1) {
            if (l & 1) res = min(res, minTree[g][l++]);
            if (r & 1) res = min(res, minTree[g][--r]);
        }
        return res;
    };

    while (q--) {
        int a, b;
        cin >> a >> b;
        long long reachable = 0;  // all sums 0..reachable can be paid
        for (int g = 0; g < GROUPS; g++) {
            int l = lower_bound(where[g].begin(), where[g].end(), a) - where[g].begin();
            int r = upper_bound(where[g].begin(), where[g].end(), b) - where[g].begin();
            if (l == r) continue;  // no coin of this size in the range
            // If even the smallest coin of the group is too big, sum reachable + 1 is impossible.
            if (rangeMin(g, l, r) > reachable + 1) break;
            // Otherwise every coin of the group can be added (each is < 2^(g+1) <= reachable + 1
            // after adding the smallest one), so take the whole group.
            reachable += prefix[g][r] - prefix[g][l];
        }
        cout << reachable + 1 << '\n';
    }
}
```
