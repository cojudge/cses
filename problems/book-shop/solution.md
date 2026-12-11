## Approach

This is the 0/1 knapsack problem. Let `best[b]` be the maximum pages obtainable with total price at most `b`, initially 0. For each book with price `h` and pages `s`, update `best[b] = max(best[b], best[b - h] + s)` for `b` from `x` down to `h`. Going downwards guarantees every book is used at most once. The answer is `best[x]`. A greedy by pages-per-price fails.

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
    int n, budget;
    cin >> n >> budget;
    vector<int> price(n), pages(n);
    for (int& p : price) cin >> p;
    for (int& p : pages) cin >> p;

    vector<int> best(budget + 1, 0);  // best[b] = max pages with total price <= b
    for (int i = 0; i < n; i++) {
        for (int b = budget; b >= price[i]; b--) {  // downwards: each book used once
            best[b] = max(best[b], best[b - price[i]] + pages[i]);
        }
    }
    cout << best[budget] << '\n';
}
```
