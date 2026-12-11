## Approach

Fix the top and bottom rows of a subgrid: any two columns that are black in both rows form a beautiful subgrid with those rows as its top and bottom. So for each pair of rows, count the columns black in both — call the count `c` — and add `c * (c - 1) / 2` pairs of columns. Storing each row as a bitset makes a row pair cost only `n / 64` AND and popcount operations instead of a column-by-column scan. The answer can reach about 2.5·10^11 for an all-black 3000×3000 grid, so a 64-bit counter is used.

## Complexity Analysis

- **Time Complexity:** O(n^3 / 64)
- **Space Complexity:** O(n^2 / 64)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    int words = (n + 63) / 64;
    vector<vector<unsigned long long>> bits(n, vector<unsigned long long>(words, 0ULL));
    string row;
    for (int i = 0; i < n; i++) {
        cin >> row;
        for (int c = 0; c < n; c++) {
            if (row[c] == '1') bits[i][c >> 6] |= 1ULL << (c & 63);
        }
    }

    // For a fixed pair of rows, every pair of columns that are black in
    // both rows is a beautiful subgrid: c common black cells give
    // c * (c - 1) / 2 subgrids with these two rows. Rows are bitsets, so
    // a pair costs n / 64 AND/popcount operations.
    long long answer = 0;
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            long long common = 0;
            for (int w = 0; w < words; w++) {
                common += __builtin_popcountll(bits[i][w] & bits[j][w]);
            }
            answer += common * (common - 1) / 2;
        }
    }
    cout << answer << '\n';
}
```
