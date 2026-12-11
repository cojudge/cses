## Approach

Precompute for every cell the length of the monochromatic run ending there extending left. Fix the top and bottom rows of the rectangles and maintain, for each column, whether the whole column segment between them is monochromatic (it stays monochromatic as the bottom row grows only while consecutive cells agree). For a right side `j` whose column is monochromatic, the top and bottom borders are monochromatic exactly when the left side is at or after both horizontal run starts in the top and bottom rows, and the left border is monochromatic exactly when the left column is monochromatic; a prefix count of monochromatic columns therefore gives the number of valid left sides for this right side, all having the letter of the bottom-right corner. Summing over all row pairs counts every border rectangle once.

## Complexity Analysis

- **Time Complexity:** O(n^3) for the O(n) work per pair of top/bottom rows
- **Space Complexity:** O(n^2) for the run table, O(n) otherwise

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, k;
    if (!(cin >> n >> k)) return 0;
    vector<string> grid(n);
    for (int i = 0; i < n; ++i) cin >> grid[i];

    // right_run[cell] = length of the run of equal letters ending at
    // the cell extending left.
    vector<short> right_run(n * n);
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            int cell = i * n + j;
            right_run[cell] = (j > 0 && grid[i][j - 1] == grid[i][j])
                                  ? right_run[cell - 1] + 1
                                  : 1;
        }
    }

    // Fix the top and bottom rows. col_mono[j] says the column segment
    // between them is monochromatic. For a right side j with
    // col_mono[j] true, the left side must lie at or after both
    // horizontal run starts in the top and bottom rows and at a
    // monochromatic column; those left sides are counted with a
    // prefix count of col_mono.
    vector<long long> answer(k, 0);
    vector<char> col_mono(n);
    vector<int> pref(n + 1, 0);
    for (int top = 0; top < n; ++top) {
        fill(col_mono.begin(), col_mono.end(), 1);
        for (int bottom = top; bottom < n; ++bottom) {
            if (bottom > top) {
                for (int j = 0; j < n; ++j) {
                    if (grid[bottom][j] != grid[bottom - 1][j]) col_mono[j] = 0;
                }
            }
            pref[0] = 0;
            for (int j = 0; j < n; ++j) pref[j + 1] = pref[j] + (col_mono[j] ? 1 : 0);
            for (int j = 0; j < n; ++j) {
                if (!col_mono[j]) continue;
                int leftmost = max(j - right_run[top * n + j] + 1,
                                   j - right_run[bottom * n + j] + 1);
                answer[grid[bottom][j] - 'A'] += pref[j + 1] - pref[leftmost];
            }
        }
    }

    for (int i = 0; i < k; ++i) cout << answer[i] << '\n';
    return 0;
}
```
