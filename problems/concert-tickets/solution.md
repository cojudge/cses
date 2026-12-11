## Approach

Keep the unsold ticket prices in a sorted multiset. For a customer with limit `t`, find the first price greater than `t` (`upper_bound`); the ticket just before it is the most expensive affordable one. Print it and erase that single copy, or print -1 if there is none. Each customer is then one logarithmic search and one erase.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    multiset<int> tickets;
    for (int i = 0; i < n; i++) {
        int h;
        cin >> h;
        tickets.insert(h);
    }
    for (int i = 0; i < m; i++) {
        int t;
        cin >> t;
        auto it = tickets.upper_bound(t);  // first ticket that is too expensive
        if (it == tickets.begin()) {
            cout << -1 << '\n';
        } else {
            --it;                          // most expensive affordable ticket
            cout << *it << '\n';
            tickets.erase(it);             // erase exactly one copy
        }
    }
}
```
