## Approach

Arithmetic modulo the prime `P` forms a field, so Gaussian elimination works exactly as over the reals, with division replaced by multiplication with the modular inverse `a^(P−2)`. Process the columns left to right. For each column, find a row at or below the current one with a non-zero entry, swap it up, scale it so the pivot becomes 1, and eliminate the column from all rows below. Columns without a pivot correspond to free variables. After elimination, any remaining row of the form `0 = c` with `c ≠ 0` means there is no solution. Otherwise set the free variables to 0 and determine the pivot variables by back substitution. Products of two reduced values stay below `2^63`.

## Complexity Analysis

- **Time Complexity:** O(n · m · min(n, m))
- **Space Complexity:** O(n · m)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

const long long P = 1'000'000'007;

long long power(long long base, long long exp) {
    long long result = 1;
    base %= P;
    while (exp > 0) {
        if (exp & 1) result = result * base % P;
        base = base * base % P;
        exp >>= 1;
    }
    return result;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<long long>> eq(n, vector<long long>(m + 1));  // last column = right side
    for (auto &row : eq)
        for (auto &v : row) cin >> v;

    // Forward elimination to row echelon form.
    vector<int> pivotOfRow;
    int rank = 0;
    for (int col = 0; col < m && rank < n; col++) {
        int pivot = rank;
        while (pivot < n && eq[pivot][col] == 0) pivot++;
        if (pivot == n) continue;  // free variable
        swap(eq[pivot], eq[rank]);
        long long inverse = power(eq[rank][col], P - 2);
        for (int j = col; j <= m; j++) eq[rank][j] = eq[rank][j] * inverse % P;  // pivot becomes 1
        for (int i = rank + 1; i < n; i++) {
            long long factor = eq[i][col];
            if (factor == 0) continue;
            for (int j = col; j <= m; j++) eq[i][j] = ((eq[i][j] - factor * eq[rank][j]) % P + P) % P;
        }
        pivotOfRow.push_back(col);
        rank++;
    }
    // 0 = non-zero means the system is inconsistent.
    for (int i = rank; i < n; i++)
        if (eq[i][m] != 0) {
            cout << -1 << '\n';
            return 0;
        }

    // Back substitution; free variables are 0.
    vector<long long> x(m, 0);
    for (int i = rank - 1; i >= 0; i--) {
        int col = pivotOfRow[i];
        long long value = eq[i][m];
        for (int j = col + 1; j < m; j++) value = ((value - eq[i][j] * x[j]) % P + P) % P;
        x[col] = value;
    }
    for (int j = 0; j < m; j++) cout << x[j] << (j + 1 == m ? '\n' : ' ');
}
```
