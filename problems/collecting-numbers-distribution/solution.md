## Approach

Let `pos[x]` be the position of `x`. A round ends after collecting `x` exactly when `x + 1` lies to the left of `x`, so the number of rounds is `1 +` the number of `x` with `pos[x+1] < pos[x]`. That is one plus the number of descents of the inverse permutation. Inversion is a bijection on permutations, so the answer for `k` is the Eulerian number `A(n, k−1)`: the number of permutations of `n` elements with `k−1` descents. Inserting the value `m` into a permutation of `m−1` elements, either at the end or inside a descent, keeps the descent count. The other `m − d` gaps (inside an ascent, or at the front) add one descent. This gives `A(m, d) = (d+1)·A(m−1, d) + (m−d)·A(m−1, d−1)`. Keep one row at a time, modulo `10^9 + 7`.

## Complexity Analysis

- **Time Complexity:** O(n²)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

const long long MOD = 1'000'000'007LL;

int main() {
    int n;
    cin >> n;
    // eulerian[d] = number of permutations of the current size with d descents
    vector<long long> eulerian(n + 1, 0), next(n + 1, 0);
    eulerian[0] = 1;  // size 1
    for (int size = 2; size <= n; size++) {
        for (int d = 0; d < size; d++) {
            long long keep = (d + 1) * eulerian[d] % MOD;                  // insert into a descent or at the end
            long long add = d > 0 ? (size - d) * eulerian[d - 1] % MOD : 0; // insert into an ascent or at the front
            next[d] = (keep + add) % MOD;
        }
        swap(eulerian, next);
    }
    // k rounds  <=>  k - 1 descents of the inverse permutation
    string out;
    for (int k = 1; k <= n; k++) out += to_string(eulerian[k - 1]) + '\n';
    cout << out;
}
```
