## Approach

Add coin types one at a time. After handling the first `i` coin types, `ways[s]` is the number of multisets of those types with sum `s`. Adding coin `c` gives `ways[s] += ways[s - c]` for `s` increasing from `c`: the new multisets are those using at least one coin `c`, obtained by appending one more `c` to a multiset for `s - c`. Because each type is processed in a fixed order, every multiset is counted exactly once. Take everything modulo 10^9+7.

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
    const int MOD = 1'000'000'007;
    int n, target;
    cin >> n >> target;
    vector<int> coins(n);
    for (int& c : coins) cin >> c;

    vector<int> ways(target + 1, 0);
    ways[0] = 1;
    for (int c : coins) {  // coins outside: each multiset counted once
        for (int sum = c; sum <= target; sum++) {
            ways[sum] += ways[sum - c];
            if (ways[sum] >= MOD) ways[sum] -= MOD;
        }
    }
    cout << ways[target] << '\n';
}
```
