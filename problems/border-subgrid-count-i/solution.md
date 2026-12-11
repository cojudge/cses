## Approach

Precompute for every cell the lengths of the monochromatic runs ending there extending left (`right`) and up (`up`). A square of side `s` ending at `(i, j)` has its bottom and right borders monochromatic exactly when both runs at `(i, j)` are at least `s`, which bounds the candidate sizes by `lim = min(right[i][j], up[i][j])`; for those sizes the remaining two borders are monochromatic exactly when the run ending at the top-right corner `(i-s+1, j)` and the run ending at the bottom-left corner `(i, j-s+1)` also reach `s` (the corner letters then automatically agree with the letter of `(i, j)`). Counting the sizes passing both checks for every cell gives the per-letter totals.

## Complexity Analysis

- **Time Complexity:** O(n^2 + sum over cells of min(right, up)) — linearithmic in practice on non-uniform grids, O(n^3) worst case on a uniform grid
- **Space Complexity:** O(n^2) for the two run-length tables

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

    // right_run[i*n+j] / up_run[i*n+j]: lengths of the runs of equal
    // letters ending at (i, j) extending left and up.
    vector<short> right_run(n * n), up_run(n * n);
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            int cell = i * n + j;
            right_run[cell] = (j > 0 && grid[i][j - 1] == grid[i][j])
                                  ? right_run[cell - 1] + 1
                                  : 1;
            up_run[cell] = (i > 0 && grid[i - 1][j] == grid[i][j])
                               ? up_run[cell - n] + 1
                               : 1;
        }
    }

    // A square of side s ending at (i, j) has a monochromatic border
    // (necessarily the letter of (i, j)) iff the bottom and right runs
    // at (i, j) reach s -- so s <= min(right, up) -- and the top row
    // run at (i-s+1, j) and the left column run at (i, j-s+1) also
    // reach s.
    vector<long long> answer(k, 0);
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            int cell = i * n + j;
            int lim = min(right_run[cell], up_run[cell]);
            int letter = grid[i][j] - 'A';
            for (int s = 1; s <= lim; ++s) {
                int t = i - s + 1;
                int l = j - s + 1;
                if (right_run[t * n + j] >= s && up_run[i * n + l] >= s) {
                    ++answer[letter];
                }
            }
        }
    }

    for (int i = 0; i < k; ++i) cout << answer[i] << '\n';
    return 0;
}
```
