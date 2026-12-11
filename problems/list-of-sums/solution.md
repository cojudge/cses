## Approach

Sort the given pair sums. In the sorted reconstruction `a0 ≤ a1 ≤ …`, the two smallest sums are `a0+a1` and `a0+a2`, and `a1+a2` is some element `v` of the list. Trying each distinct candidate `v` (parities and positivity included) determines `a0 = (b0+b1−v)/2`, `a1 = b0−a0` and `a2 = b1−a0`. With those found and their three pair sums removed from the multiset, the smallest remaining sum must be `a0` plus the next element, so each subsequent element is read off directly and its pair sums with all elements found so far are removed; a wrong candidate quickly demands a missing sum. The candidate coming from any valid original list always completes the reconstruction, and the multiset is empty exactly when all pair sums are matched.

## Complexity Analysis

- **Time Complexity:** O(attempts · n² log n) worst case for the candidate trials, each reconstruction removing O(n²) pair sums from an ordered multiset; in practice only a few candidates are tried
- **Space Complexity:** O(n²) for the pair-sum multiset

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

bool remove_one(map<long long, int>& counts, long long value) {
    auto it = counts.find(value);
    if (it == counts.end()) return false;
    if (--(it->second) == 0) counts.erase(it);
    return true;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    int m = n * (n - 1) / 2;
    vector<long long> b(m);
    for (int i = 0; i < m; ++i) cin >> b[i];
    sort(b.begin(), b.end());

    map<long long, int> base_counts;
    for (long long v : b) base_counts[v]++;

    long long b0 = b[0], b1 = b[1], b2 = b[2];
    vector<long long> answer;
    bool found = false;

    // Try candidate values v for a1 + a2 (in increasing order). Each
    // determines a0 = (b0 + b1 - v) / 2, a1 = b0 - a0 and a2 = b1 - a0;
    // then repeatedly take the next element as (smallest remaining
    // sum) - a0 and remove its pair sums with all elements found so
    // far. The v coming from any valid original list always succeeds.
    for (int idx = 0; idx < m && !found; ++idx) {
        long long v = b[idx];
        if (idx > 0 && v == b[idx - 1]) continue;
        if (v < b2) continue;
        long long numerator = b0 + b1 - v;
        if (numerator < 2 || (numerator & 1LL)) continue;
        long long a0 = numerator / 2;
        long long a1 = b0 - a0;
        long long a2 = b1 - a0;
        if (a0 < 1 || a1 < a0 || a2 < a1) continue;

        map<long long, int> rem = base_counts;
        if (!remove_one(rem, b0) || !remove_one(rem, b1) || !remove_one(rem, v)) continue;

        vector<long long> g = {a0, a1, a2};
        bool ok = true;
        while ((int)g.size() < n && ok) {
            if (rem.empty()) {
                ok = false;
                break;
            }
            long long smallest = rem.begin()->first;
            long long x = smallest - a0;
            if (x < 1 || x < g.back()) {
                ok = false;
                break;
            }
            for (long long gelem : g) {
                if (!remove_one(rem, x + gelem)) {
                    ok = false;
                    break;
                }
            }
            if (ok) g.push_back(x);
        }
        if (ok && (int)g.size() == n && rem.empty()) {
            answer = g;
            found = true;
        }
    }

    for (int i = 0; i < n; ++i) {
        if (i) cout << ' ';
        cout << answer[i];
    }
    cout << '\n';
    return 0;
}
```
