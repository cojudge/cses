## Approach

The total `n(n+1)/2` must be even, otherwise the answer is 0. Let `target` be half of it. Count the subsets of `{1, ..., n-1}` with sum `target` using a 0/1 knapsack (`ways[s] += ways[s - v]` for `s` descending). Fixing `n` into the second set removes the double counting of unordered splits: each split has exactly one set that does not contain `n`, and that set is a subset of `{1..n-1}` summing to `target`. This avoids a modular inverse of 2.

## Complexity Analysis

- **Time Complexity:** O(n · n^2) = O(n^3) in the worst case (sum about n^2/4)
- **Space Complexity:** O(n^2)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    const int MOD = 1'000'000'007;
    int n;
    cin >> n;
    long long total = 1LL * n * (n + 1) / 2;
    if (total % 2 == 1) {
        cout << 0 << '\n';
        return 0;
    }
    int target = total / 2;

    // subsets of {1..n-1} with sum `target`; n itself always goes to the other set
    vector<int> ways(target + 1, 0);
    ways[0] = 1;
    for (int value = 1; value < n; value++) {
        for (int sum = target; sum >= value; sum--) {
            ways[sum] += ways[sum - value];
            if (ways[sum] >= MOD) ways[sum] -= MOD;
        }
    }
    cout << ways[target] << '\n';
}
```
