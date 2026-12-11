## Approach

Let `steps[v]` be the minimum number of steps from `v` to 0, with `steps[0] = 0`. From `v` we can subtract any non-zero digit of `v`, so `steps[v] = 1 + min(steps[v - d])` over the digits `d` of `v`. Fill the table for `v = 1..n`. Subtracting the smallest digit greedily is wrong, since it can leave many steps.

## Complexity Analysis

- **Time Complexity:** O(n log n) (each number has O(log n) digits)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> steps(n + 1, INT_MAX);
    steps[0] = 0;
    for (int value = 1; value <= n; value++) {
        for (int rest = value; rest > 0; rest /= 10) {
            int digit = rest % 10;
            if (digit > 0) steps[value] = min(steps[value], steps[value - digit] + 1);
        }
    }
    cout << steps[n] << '\n';
}
```
