## Approach

Let `best[s]` be the fewest coins that sum to `s`, with `best[0] = 0` and everything else infinity. For each sum, try every coin as the last one: `best[s] = min(best[s - c] + 1)` over coins `c <= s` with a reachable remainder. If `best[x]` is still infinity the sum is impossible. Greedy (largest coin first) is wrong for general coin sets.

## Complexity Analysis

- **Time Complexity:** O(n · x)
- **Space Complexity:** O(x)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, target;
    cin >> n >> target;
    vector<int> coins(n);
    for (int& c : coins) cin >> c;

    const int INF = INT_MAX / 2;
    vector<int> best(target + 1, INF);  // best[s] = fewest coins summing to s
    best[0] = 0;
    for (int sum = 1; sum <= target; sum++) {
        for (int c : coins) {
            if (c <= sum && best[sum - c] + 1 < best[sum]) {
                best[sum] = best[sum - c] + 1;
            }
        }
    }
    cout << (best[target] >= INF ? -1 : best[target]) << '\n';
}
```
