## Approach

In an optimal layout the houses served by one school form a contiguous block, and for a block the best school house is a weighted median of its children counts. Prefix sums of `c` and of `c[i] * i` give any block's cost in O(1) once its median is known; expanding the right end for a fixed left end only moves the median rightward, so all `O(n^2)` block costs are precomputed in quadratic time. The DP over the number of schools, `dp[t][i] = min_j dp[t-1][j] + cost(j+1..i)`, has monotone optima for this cost, so divide-and-conquer optimization evaluates each layer by scanning only the relevant range of last cuts. Costs fit in signed 64 bits (at most about 9·10^18).

## Complexity Analysis

- **Time Complexity:** O(k · n log n) worst-case scans with O(n^2) cost precomputation
- **Space Complexity:** O(n^2)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int n;
vector<long long> costFlat;  // costFlat[l * n + r], houses are 0-based
vector<long long> dpPrev, dpCurr;
int layer;
const long long INF = (long long)9100000000000000000LL;

void compute(int l, int r, int optL, int optR) {
    if (l > r) return;
    int mid = (l + r) / 2;
    long long best = INF;
    int bestK = optR;
    int start = max(optL, layer - 1);
    int end = min(mid - 1, optR);
    for (int j = start; j <= end; j++) {
        if (dpPrev[j] == INF) continue;
        long long val = dpPrev[j] + costFlat[(size_t)j * n + (mid - 1)];
        if (val < best) {
            best = val;
            bestK = j;
        }
    }
    dpCurr[mid] = best;
    compute(l, mid - 1, optL, bestK);
    compute(mid + 1, r, bestK, optR);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int k;
    if (!(cin >> n >> k)) return 0;
    vector<long long> c(n);
    for (auto& v : c) cin >> v;
    if (k >= n) {
        cout << 0 << '\n';
        return 0;
    }

    vector<long long> prefW(n + 1, 0), prefWC(n + 1, 0);
    for (int i = 0; i < n; i++) {
        prefW[i + 1] = prefW[i] + c[i];
        prefWC[i + 1] = prefWC[i] + c[i] * i;
    }

    // cost[l][r]: minimum walking distance for houses l..r served by one
    // school, placed at a weighted median of the interval. As r grows for
    // fixed l, the median only moves right, so all costs take O(n^2).
    costFlat.assign((size_t)n * n, 0);
    for (int l = 0; l < n; l++) {
        int med = l;
        for (int r = l; r < n; r++) {
            long long total = prefW[r + 1] - prefW[l];
            long long need = (total + 1) / 2;
            while (prefW[med + 1] - prefW[l] < need) med++;
            long long leftW = prefW[med] - prefW[l];
            long long leftWC = prefWC[med] - prefWC[l];
            long long rightW = prefW[r + 1] - prefW[med + 1];
            long long rightWC = prefWC[r + 1] - prefWC[med + 1];
            __int128 val = (__int128)med * leftW - leftWC + rightWC - (__int128)med * rightW;
            costFlat[(size_t)l * n + r] = (long long)val;
        }
    }

    dpPrev.assign(n + 1, INF);
    dpCurr.assign(n + 1, INF);
    dpPrev[0] = 0;
    for (layer = 1; layer <= k; layer++) {
        fill(dpCurr.begin(), dpCurr.end(), INF);
        compute(layer, n, layer - 1, n - 1);
        dpCurr.swap(dpPrev);
    }
    cout << dpPrev[n] << '\n';
}
```
