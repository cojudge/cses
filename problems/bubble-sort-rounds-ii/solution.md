## Approach

In one bubble sort round an element moves left at most once, so after `k` rounds every element is at a position at least `initialPos - k`, and the resulting array is the lexicographically-by-value greedy assignment respecting exactly those bounds: process the elements in increasing value order (ties by initial position, matching bubble sort's stability) and give each the earliest still-free position that is at least `initialPos - k`, maintained with an ordered set of free positions. Elements that need to move left get as far left as the limit allows once smaller elements have taken their places, and larger elements fill the remaining slots, which reproduces the simultaneous effect of the `k` rounds.

## Complexity Analysis

- **Time Complexity:** O(n log n) for sorting the elements and the balanced-tree assignments
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    long long k;
    if (!(cin >> n >> k)) return 0;
    vector<int> x(n);
    for (int i = 0; i < n; ++i) cin >> x[i];

    // Order elements by increasing value, ties by initial position.
    vector<int> order(n);
    iota(order.begin(), order.end(), 0);
    sort(order.begin(), order.end(), [&](int a, int b) {
        if (x[a] != x[b]) return x[a] < x[b];
        return a < b;
    });

    // After k rounds an element can have moved left at most k
    // positions. Processing elements in increasing value order
    // and giving each the earliest still-free position at least
    // initialPos - k yields exactly the array bubble sort
    // reaches after k rounds.
    set<int> available;
    for (int i = 0; i < n; ++i) available.insert(i);
    vector<int> result(n);
    for (int idx : order) {
        long long lo = max(0LL, (long long)idx - k);
        auto it = available.lower_bound((int)lo);
        result[*it] = x[idx];
        available.erase(it);
    }

    for (int i = 0; i < n; ++i) {
        if (i) cout << ' ';
        cout << result[i];
    }
    cout << '\n';
    return 0;
}
```
