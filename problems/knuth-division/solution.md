## Approach

Let `cost(i, j)` be the minimum cost of cutting the piece `x[i..j]` into single elements. The first cut of that piece costs `sum(i..j)` regardless of where it happens, so `cost(i, j) = sum(i..j) + min_k (cost(i, k) + cost(k+1, j))`, with `cost(i, i) = 0`. Evaluating this directly is O(n³), too slow for `n = 5000`. The weights satisfy the quadrangle inequality, so Knuth's optimisation applies: the best split point satisfies `opt(i, j−1) ≤ opt(i, j) ≤ opt(i+1, j)`. Scanning only that window for every interval (processed by increasing length) makes the total work O(n²), because the windows of one diagonal telescope. (Equivalently, the answer is the cost of an optimal alphabetic binary tree, which the Garsia–Wachs algorithm also computes.) Costs reach about `5000 · 5000 · 10^9`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n²)
- **Space Complexity:** O(n²)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> prefix(n + 1, 0);
    for (int i = 1; i <= n; i++) {
        long long x;
        cin >> x;
        prefix[i] = prefix[i - 1] + x;
    }
    // cost[i][j] for 1 <= i <= j <= n, stored in jagged rows: cost[i][j - i].
    // best[i][j] = split point k (piece i..k and k+1..j) achieving cost[i][j].
    vector<vector<long long>> cost(n + 2);
    vector<vector<int>> best(n + 2);
    for (int i = 1; i <= n; i++) {
        cost[i].assign(n - i + 1, 0);
        best[i].assign(n - i + 1, i);
    }
    auto C = [&](int i, int j) -> long long & { return cost[i][j - i]; };
    auto B = [&](int i, int j) -> int & { return best[i][j - i]; };

    // Rows from the bottom up, each row left to right: cost(i, j-1), cost(i, k) and
    // cost(k+1, j) (rows below i) are all known when cost(i, j) is computed.
    for (int i = n - 1; i >= 1; i--) {
        for (int j = i + 1; j <= n; j++) {
            // Knuth: best(i, j-1) <= best(i, j) <= best(i+1, j)
            int from = B(i, j - 1), to = min(B(i + 1, j), j - 1);
            long long bestCost = LLONG_MAX;
            int bestSplit = from;
            for (int k = from; k <= to; k++) {
                long long candidate = C(i, k) + C(k + 1, j);
                if (candidate < bestCost) {
                    bestCost = candidate;
                    bestSplit = k;
                }
            }
            C(i, j) = bestCost + prefix[j] - prefix[i - 1];  // pay for cutting the whole piece
            B(i, j) = bestSplit;
        }
    }
    cout << C(1, n) << '\n';
}
```
