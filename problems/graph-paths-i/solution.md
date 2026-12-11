## Approach

Let `A` be the adjacency matrix (`A[a][b]` = number of edges `a → b`). Entry `(i, j)` of `A^k` is the number of walks with exactly `k` edges from `i` to `j`, because each matrix multiplication extends walks by one edge and sums over the middle node. Compute `A^k` by repeated squaring, using O(log k) matrix multiplications of size `n × n`, and print entry `(1, n)`. Reduce modulo `10^9+7` after each product. A product of two reduced values is below `2^63`, but it overflows 32-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n³ log k)
- **Space Complexity:** O(n²)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

const long long MOD = 1'000'000'007;
using Matrix = vector<vector<long long>>;

Matrix multiply(const Matrix &a, const Matrix &b) {
    int n = a.size();
    Matrix c(n, vector<long long>(n, 0));
    for (int i = 0; i < n; i++)
        for (int t = 0; t < n; t++) {
            if (a[i][t] == 0) continue;
            for (int j = 0; j < n; j++) c[i][j] = (c[i][j] + a[i][t] * b[t][j]) % MOD;  // < 2^63
        }
    return c;
}

int main() {
    int n, m;
    long long k;
    cin >> n >> m >> k;
    Matrix adjacency(n, vector<long long>(n, 0));
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        adjacency[a - 1][b - 1]++;
    }
    // result = adjacency^k by repeated squaring; entry (i, j) counts walks of length k.
    Matrix result(n, vector<long long>(n, 0));
    for (int i = 0; i < n; i++) result[i][i] = 1;
    while (k > 0) {
        if (k & 1) result = multiply(result, adjacency);
        adjacency = multiply(adjacency, adjacency);
        k >>= 1;
    }
    cout << result[0][n - 1] << '\n';
}
```
