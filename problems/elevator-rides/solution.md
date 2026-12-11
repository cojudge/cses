## Approach

With `n ≤ 20`, a DP over all `2^n` subsets of people works. For a subset `S`, store the pair `(rides, last)`: the minimum number of rides that carries exactly the people in `S`, and among such schedules the smallest weight in the last, still-open ride. Compare pairs lexicographically: fewer rides is always better, and with equal rides a lighter last ride leaves more room. To compute `S`, try every person `i` in `S` as the one added last to `S \ {i}`: they join the open ride if it stays within `x`, otherwise they start a new ride. Start from the empty set with one empty open ride, i.e. `(1, 0)`; the answer is the ride count for the full set.

## Complexity Analysis

- **Time Complexity:** O(2^n · n)
- **Space Complexity:** O(2^n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    long long capacity;
    cin >> n >> capacity;
    vector<long long> weight(n);
    for (auto& w : weight) cin >> w;

    // best[mask] = (rides used, weight in the last ride), minimised lexicographically
    vector<pair<int, long long>> best(1 << n, {INT_MAX, LLONG_MAX});
    best[0] = {1, 0};  // one empty ride is open
    for (int mask = 1; mask < (1 << n); mask++) {
        for (int person = 0; person < n; person++) {
            if (!(mask >> person & 1)) continue;
            auto [rides, load] = best[mask ^ (1 << person)];
            pair<int, long long> option;
            if (load + weight[person] <= capacity)
                option = {rides, load + weight[person]};  // fits into the open ride
            else
                option = {rides + 1, weight[person]};     // start a new ride
            best[mask] = min(best[mask], option);
        }
    }
    cout << best[(1 << n) - 1].first << '\n';
}
```
