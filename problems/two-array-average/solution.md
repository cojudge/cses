## Approach

For a candidate average `λ`, a pair of prefixes `(i, j)` achieves average at least `λ` exactly when `(prefixA[i] - λ·i) + (prefixB[j] - λ·j) >= 0`. The two terms depend on `i` and `j` independently, so feasibility is decided by the two separate prefix maxima. Feasibility is monotone in `λ`, so binary search finds the largest feasible `λ` (the optimum average), keeping the argmax pair from feasible steps; 80 iterations bring the interval far below the required `10^-6` tolerance. Prefix sums are 64-bit, and the scan per iteration is linear.

## Complexity Analysis

- **Time Complexity:** O(n log(1/ε)) with ~80 iterations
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
    vector<long long> pa(n + 1, 0), pb(n + 1, 0);
    for (int i = 1; i <= n; i++) {
        long long v;
        cin >> v;
        pa[i] = pa[i - 1] + v;
    }
    for (int i = 1; i <= n; i++) {
        long long v;
        cin >> v;
        pb[i] = pb[i - 1] + v;
    }

    // Parametric search: for a candidate average lam, the best selection
    // value is max_i (pa[i] - lam*i) + max_j (pb[j] - lam*j) (the two
    // prefixes are independent). This is >= 0 iff some pair achieves
    // average at least lam, so binary search the largest feasible lam
    // and keep the argmax pair seen at feasible steps.
    double lo = 0.0, hi = 2e9;
    int bestI = 1, bestJ = 1;
    for (int iter = 0; iter < 80; iter++) {
        double lam = (lo + hi) / 2;
        double bestA = -1e300, bestB = -1e300;
        int bi = 1, bj = 1;
        for (int i = 1; i <= n; i++) {
            double v = (double)pa[i] - lam * i;
            if (v > bestA) {
                bestA = v;
                bi = i;
            }
        }
        for (int j = 1; j <= n; j++) {
            double v = (double)pb[j] - lam * j;
            if (v > bestB) {
                bestB = v;
                bj = j;
            }
        }
        if (bestA + bestB >= 0) {
            lo = lam;
            bestI = bi;
            bestJ = bj;
        } else {
            hi = lam;
        }
    }
    cout << bestI << ' ' << bestJ << '\n';
}
```
