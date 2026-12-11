## Approach

Each method has a direct formula. Adjacent swaps must fix every inversion exactly once, giving the inversion count (Fenwick tree over values). Swapping any two elements sorts each cycle of the permutation `i -> p[i]` in `length - 1` swaps, totalling `n` minus the number of cycles. Moving an element anywhere leaves the unmoved elements in their relative order, so they must form an increasing subsequence, and keeping a longest such subsequence (patience sorting) is optimal. Moving elements to the front leaves the unmoved elements as a suffix of the final sorted array — the largest values in increasing order — so scan values downward from `n` while their positions keep decreasing and move all the rest.

## Complexity Analysis

- **Time Complexity:** O(n log n) for the inversion count and LIS computations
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
        for (int i = idx; i <= n; i += i & -i) bit[i] += delta;
    }
    int sum_up_to(int idx) const {
        int s = 0;
        for (int i = idx; i > 0; i -= i & -i) s += bit[i];
        return s;
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    vector<int> p(n + 1);
    vector<int> pos_of_value(n + 1);
    for (int i = 1; i <= n; ++i) {
        cin >> p[i];
        pos_of_value[p[i]] = i;
    }

    // Method 1: inversion count (adjacent swaps).
    Fenwick bit(n);
    long long inversions = 0;
    for (int i = 1; i <= n; ++i) {
        int not_greater_before = bit.sum_up_to(p[i]);
        inversions += (i - 1) - not_greater_before;
        bit.add(p[i], 1);
    }

    // Method 2: minimum swaps of any two elements = n - cycles in
    // the permutation i -> p[i].
    vector<char> visited(n + 1, 0);
    int cycles = 0;
    for (int i = 1; i <= n; ++i) {
        if (visited[i]) continue;
        ++cycles;
        int cur = i;
        while (!visited[cur]) {
            visited[cur] = 1;
            cur = p[cur];
        }
    }
    long long swap_any = n - cycles;

    // Method 3: move any element anywhere = n - (longest increasing
    // subsequence length), by patience sorting.
    vector<int> tails;
    for (int i = 1; i <= n; ++i) {
        auto it = lower_bound(tails.begin(), tails.end(), p[i]);
        if (it == tails.end()) tails.push_back(p[i]);
        else *it = p[i];
    }
    long long move_anywhere = n - (long long)tails.size();

    // Method 4: move elements to the front. Unmoved elements form
    // a suffix of the sorted array (the largest values) appearing
    // in order; scan values downward while positions decrease.
    int kept = 0;
    int prev_pos = INT_MAX;
    for (int v = n; v >= 1; --v) {
        if (pos_of_value[v] < prev_pos) {
            ++kept;
            prev_pos = pos_of_value[v];
        } else {
            break;
        }
    }
    long long move_to_front = n - kept;

    cout << inversions << ' ' << swap_any << ' ' << move_anywhere << ' ' << move_to_front << '\n';
    return 0;
}
```
