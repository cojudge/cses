## Approach

The strongly connected components of a tournament are linearly ordered: between two components all edges point the same way, and the condensation is itself a tournament without cycles, i.e. transitive. So a tournament with `k` components is described by choosing the node set of the top component (the one that beats everyone else), a strongly connected tournament on it, and a tournament with `k − 1` components on the remaining nodes. All edges from the top component to the rest are then forced. With `S(i)` the number of strongly connected tournaments on `i` labelled nodes, this gives `D(m, k) = Σ_i C(m, i) · S(i) · D(m − i, k − 1)`, with `D(0, 0) = 1`. The same decomposition, summed over all `k`, yields `S`: `S(m) = 2^(m(m−1)/2) − Σ_{i<m} C(m, i) · S(i) · 2^((m−i)(m−i−1)/2)`.

## Complexity Analysis

- **Time Complexity:** O(n³) (about n³/6 multiply-adds)
- **Space Complexity:** O(n²)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

const long long MOD = 1'000'000'007LL;

int main() {
    int n;
    cin >> n;

    vector<vector<long long>> binom(n + 1, vector<long long>(n + 1, 0));
    for (int i = 0; i <= n; i++) {
        binom[i][0] = 1;
        for (int j = 1; j <= i; j++) binom[i][j] = (binom[i - 1][j - 1] + binom[i - 1][j]) % MOD;
    }

    // allTournaments[m] = 2^(m(m-1)/2): one free direction per pair
    vector<long long> allTournaments(n + 1, 1);
    for (int m = 1; m <= n; m++) {
        long long value = allTournaments[m - 1];
        for (int i = 0; i < m - 1; i++) value = value * 2 % MOD;  // m-1 new pairs
        allTournaments[m] = value;
    }

    // strong[m] = strongly connected tournaments on m nodes:
    // subtract tournaments whose top component has size i < m.
    vector<long long> strong(n + 1, 0);
    for (int m = 1; m <= n; m++) {
        long long value = allTournaments[m];
        for (int i = 1; i < m; i++)
            value = (value - binom[m][i] * strong[i] % MOD * allTournaments[m - i] % MOD + MOD) % MOD;
        strong[m] = value;
    }

    // ways[m][k] = tournaments on m nodes with k strongly connected components
    vector<vector<long long>> ways(n + 1, vector<long long>(n + 1, 0));
    ways[0][0] = 1;
    for (int m = 1; m <= n; m++)
        for (int top = 1; top <= m; top++) {          // size of the top component
            long long chooseTop = binom[m][top] * strong[top] % MOD;
            if (chooseTop == 0) continue;
            for (int k = 1; k <= m - top + 1; k++)
                ways[m][k] = (ways[m][k] + chooseTop * ways[m - top][k - 1]) % MOD;
        }

    string out;
    for (int k = 1; k <= n; k++) out += to_string(ways[n][k]) + '\n';
    cout << out;
}
```
