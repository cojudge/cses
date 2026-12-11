## Approach

The final value always has the same parity as the total sum (replacing `a, b` by `|a - b|` preserves the sum modulo 2 up to sign), and `0` is attainable exactly when the numbers can be signed `+`/`-` to sum to zero — equivalently, when some subset sums to half the total (checked with a subset-sum DP, n ≤ 1000 and values ≤ 1000). Given such a signing, maintain piles with signed values whose absolute values are the actual numbers present. Merging two piles of opposite signs yields their signed sum, and merging equal signs yields their signed difference; in both cases the resulting unsigned value equals `|a - b|` of the two pile values, as required. Preferring opposite-sign merges (largest resulting magnitude first) keeps the invariant and ends at a single pile of signed value zero, i.e. the number `0`, exactly when a signing exists.

## Complexity Analysis

- **Time Complexity:** O(n · sum) for the subset-sum DP, plus O(n^2 · n) for the naive pile-merging scans
- **Space Complexity:** O(sum)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    vector<int> x(n);
    long long total = 0;
    for (int i = 0; i < n; i++) {
        cin >> x[i];
        total += x[i];
    }
    if (total % 2 != 0) {
        cout << -1 << '\n';
        return 0;
    }
    int half = (int)(total / 2);

    // Subset-sum DP with parent tracking: assign +1 to chosen elements.
    vector<int> parentSum(half + 1, -2);
    vector<int> parentIdx(half + 1, -1);
    parentSum[0] = -1;
    for (int i = 0; i < n; i++) {
        for (int s = half - x[i]; s >= 0; s--) {
            if (parentSum[s] != -2 && parentSum[s + x[i]] == -2) {
                parentSum[s + x[i]] = s;
                parentIdx[s + x[i]] = i;
            }
        }
    }
    if (parentSum[half] == -2) {
        cout << -1 << '\n';
        return 0;
    }
    vector<int> sign(n, -1);
    for (int s = half; s > 0;) {
        int i = parentIdx[s];
        sign[i] = 1;
        s = parentSum[s];
    }

    struct Pile {
        long long signedVal;
        long long unsignedVal;
    };
    vector<Pile> piles;
    piles.reserve(n);
    for (int i = 0; i < n; i++) piles.push_back({(long long)sign[i] * x[i], x[i]});

    // Invariant: pile.unsignedVal == abs(pile.signedVal). Merging two
    // piles of opposite signs gives signed sum (magnitude |sum| equals
    // |a - b| of the unsigned values); merging equal signs gives the
    // signed difference. Prefer opposite-sign merges, and among them
    // the largest resulting magnitude, to keep magnitudes balanced.
    vector<pair<long long, long long>> ops;
    ops.reserve(max(n - 1, 0));
    while (piles.size() > 1) {
        int bi = -1, bj = -1;
        long long bestKey1 = 0, bestKey2 = 0;
        bool haveBest = false;
        for (size_t i = 0; i < piles.size(); i++) {
            for (size_t j = i + 1; j < piles.size(); j++) {
                long long si = piles[i].signedVal, sj = piles[j].signedVal;
                long long ns = (si * sj < 0) ? si + sj : (llabs(si) >= llabs(sj) ? si - sj : sj - si);
                long long k1 = (si * sj < 0) ? 0 : 1;
                long long k2 = -llabs(ns);
                if (!haveBest || k1 < bestKey1 || (k1 == bestKey1 && k2 < bestKey2)) {
                    haveBest = true;
                    bestKey1 = k1;
                    bestKey2 = k2;
                    bi = (int)i;
                    bj = (int)j;
                }
            }
        }
        long long si = piles[bi].signedVal, sj = piles[bj].signedVal;
        long long ui = piles[bi].unsignedVal, uj = piles[bj].unsignedVal;
        ops.push_back({ui, uj});
        long long ns;
        if (si * sj < 0) ns = si + sj;
        else if (si * sj > 0) ns = llabs(si) >= llabs(sj) ? si - sj : sj - si;
        else ns = si + sj;
        piles.erase(piles.begin() + bj);
        piles.erase(piles.begin() + bi);
        piles.push_back({ns, llabs(ns)});
    }
    if (piles[0].unsignedVal != 0) {
        cout << -1 << '\n';
        return 0;
    }
    for (auto& op : ops) {
        cout << op.first << ' ' << op.second << '\n';
    }
}
```
