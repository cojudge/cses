## Approach

Adjacently swapping a permutation into a target ordering costs the number of discordant pairs, so think of assigning each element to the increasing left side or the decreasing right side of the pyramid (the maximum element sits at the peak). For an element of value-rank `i`, every larger element lies either before or after it in the initial array. If the element goes to the left side, exactly the larger elements before it are discordant with it; if it goes to the right side, exactly the larger elements after it are discordant — and this cost depends only on the element's own side choice, not on the others', because the target order of any two elements is determined by the smaller element's side. Hence each element independently contributes the minimum of those two counts, computed for all elements by sweeping values in decreasing order with a Fenwick tree over initial positions.

## Complexity Analysis

- **Time Complexity:** O(n log n) for sorting by value and the Fenwick operations
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

struct Fenwick {
    int n;
    vector<int> bit;
    explicit Fenwick(int n_) : n(n_), bit(n_ + 1, 0) {}
    void add(int idx, int delta) {
        for (int i = idx + 1; i <= n; i += i & -i) bit[i] += delta;
    }
    // Number of inserted positions strictly before pos.
    int query_before(int pos) const {
        int sum = 0;
        for (int i = pos; i > 0; i -= i & -i) sum += bit[i];
        return sum;
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    vector<int> x(n);
    for (int i = 0; i < n; ++i) cin >> x[i];

    // Order positions by increasing value. For the element of
    // rank i, larger elements split into those before it and
    // those after it in the initial array; putting it on the
    // left side of the pyramid costs the former count and on
    // the right side the latter, independently per element.
    vector<int> order(n);
    iota(order.begin(), order.end(), 0);
    sort(order.begin(), order.end(), [&](int a, int b) { return x[a] < x[b]; });

    Fenwick bit(n);
    long long answer = 0;
    for (int i = n - 1; i >= 0; --i) {
        int pos = order[i];
        int before = bit.query_before(pos);
        int larger = n - 1 - i;
        int after = larger - before;
        answer += min(before, after);
        bit.add(pos, 1);
    }
    cout << answer << '\n';
    return 0;
}
```
