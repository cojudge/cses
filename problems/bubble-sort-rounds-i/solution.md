## Approach

In one left-to-right bubble sort round, an element can move left by at most one position (once it swaps left, the scan has already passed it), while it may move right arbitrarily far. An element must eventually cross every greater element that starts before it, so it needs at least as many rounds as that count, and it in fact crosses exactly one such greater element per round (the nearest remaining greater predecessor bubbles right across the intervening smaller elements and swaps with it during that round). Hence the number of rounds is the maximum over all elements of the number of greater predecessors, computed for all elements in O(n log n) with coordinate compression and a Fenwick tree.

## Complexity Analysis

- **Time Complexity:** O(n log n) for compression and Fenwick queries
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
    int sum_up_to(int idx) const {
        int s = 0;
        for (int i = idx + 1; i > 0; i -= i & -i) s += bit[i];
        return s;
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    vector<int> x(n);
    for (int i = 0; i < n; ++i) cin >> x[i];

    vector<int> sorted = x;
    sort(sorted.begin(), sorted.end());
    sorted.erase(unique(sorted.begin(), sorted.end()), sorted.end());

    // In one round an element moves left at most once, and it must
    // cross every greater element initially before it. The number
    // of rounds is the maximum, over all elements, of that count
    // of greater predecessors.
    Fenwick bit((int)sorted.size());
    int answer = 0;
    for (int i = 0; i < n; ++i) {
        int r = lower_bound(sorted.begin(), sorted.end(), x[i]) - sorted.begin();
        int not_greater_before = bit.sum_up_to(r);
        int greater_before = i - not_greater_before;
        answer = max(answer, greater_before);
        bit.add(r, 1);
    }
    cout << answer << '\n';
    return 0;
}
```
