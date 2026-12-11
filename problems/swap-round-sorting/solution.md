## Approach

Decompose the permutation into cycles of `i -> x[i]`. A cycle of length 1 needs no round and length 2 needs one round; any longer cycle cannot be sorted in one round (a single round is an involution, while an L-cycle with L ≥ 3 is not), so the answer is 0, 1 or 2 rounds according to the longest cycle. Two rounds always suffice: on a cycle `c[0..L-1]` (in following order), round 1 applies the reflection `tau(j) = -j (mod L)` and round 2 applies `sigma(j) = 1 - j (mod L)`. Both are involutions, hence disjoint swaps within each round, and `sigma(tau(j)) = j + 1` sends every element exactly to its target position, sorting the cycle.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    vector<int> x(n + 1);
    for (int i = 1; i <= n; i++) cin >> x[i];

    // Decompose into cycles of i -> x[i] (the element at i belongs at
    // index x[i]). Cycles of length 1 need nothing, length 2 need one
    // round, and longer cycles need two rounds (and two always suffice).
    //
    // For a cycle c[0..L-1] in following order, the element at c[j] must
    // end at c[j+1]. Round 1 applies the reflection tau(j) = -j (mod L),
    // round 2 applies sigma(j) = 1 - j (mod L); both are involutions
    // (disjoint swaps), and sigma(tau(j)) = j + 1, exactly the needed
    // rotation of the cycle.
    vector<vector<pair<int, int>>> rounds(2);
    vector<char> seen(n + 1, 0);
    bool needSecond = false;
    for (int s = 1; s <= n; s++) {
        if (seen[s]) continue;
        vector<int> cyc;
        for (int cur = s; !seen[cur]; cur = x[cur]) {
            seen[cur] = true;
            cyc.push_back(cur);
        }
        int L = (int)cyc.size();
        if (L <= 1) continue;
        if (L == 2) {
            rounds[0].push_back({cyc[0], cyc[1]});
            continue;
        }
        needSecond = true;
        vector<char> used(L, 0);
        for (int j = 0; j < L; j++) {
            int t = (L - j) % L;  // tau(j) = -j mod L
            if (t > j && !used[j]) {
                rounds[0].push_back({cyc[j], cyc[t]});
                used[j] = used[t] = 1;
            }
        }
        fill(used.begin(), used.end(), 0);
        for (int j = 0; j < L; j++) {
            int t = (1 - j) % L;
            if (t < 0) t += L;  // sigma(j) = 1 - j mod L
            if (t > j && !used[j]) {
                rounds[1].push_back({cyc[j], cyc[t]});
                used[j] = used[t] = 1;
            }
        }
    }

    int k = needSecond ? 2 : (rounds[0].empty() ? 0 : 1);
    cout << k << '\n';
    for (int r = 0; r < k; r++) {
        cout << rounds[r].size();
        for (auto& pr : rounds[r]) cout << ' ' << pr.first << ' ' << pr.second;
        cout << '\n';
    }
}
```
