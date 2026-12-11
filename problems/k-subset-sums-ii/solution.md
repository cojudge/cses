## Approach

Sort the array. Subsets of size `m` are increasing position tuples; start from the smallest tuple `(0, 1, …, m−1)`. From any tuple, the next ones are obtained by incrementing a position by one: to enumerate each tuple once, from a state whose last changed position is `p` with current index `idx` and limit, generate the same `p` incremented again (up to its limit) and the switch to position `p−1` incremented to `p`. A min-heap keyed by subset sum pops these states in increasing order, giving the `k` smallest sums.

## Complexity Analysis

- **Time Complexity:** O(n log n + k log k) for sorting and heap generation
- **Space Complexity:** O(n + k)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m, k;
    if (!(cin >> n >> m >> k)) return 0;
    vector<long long> a(n);
    for (int i = 0; i < n; ++i) cin >> a[i];
    sort(a.begin(), a.end());

    // A subset of size m is a tuple of positions p0 < p1 < ... .
    // Start from the first m positions. From a state, incrementing
    // the same position again or switching to the position just left
    // of the last changed one generates every tuple exactly once;
    // a heap keyed by the subset sum yields them in increasing order.
    // Heap entries: (sum, position changed, its new index, its limit).
    long long sum0 = 0;
    for (int i = 0; i < m; ++i) sum0 += a[i];

    using Node = tuple<long long, int, int, int>;
    priority_queue<Node, vector<Node>, greater<Node>> pq;
    if (m < n) pq.push({sum0 - a[m - 1] + a[m], m - 1, m, n});

    cout << sum0;
    int produced = 1;
    while (produced < k && !pq.empty()) {
        auto [s, p, idx, limit] = pq.top();
        pq.pop();
        cout << ' ' << s;
        ++produced;
        if (idx + 1 < limit) {
            pq.push({s - a[idx] + a[idx + 1], p, idx + 1, limit});
        }
        if (p > 0) {
            pq.push({s - a[p - 1] + a[p], p - 1, p, idx});
        }
    }
    cout << '\n';
    return 0;
}
```
