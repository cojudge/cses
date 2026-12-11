## Approach

Fix the bottom row of the rectangles. For each column, its height is the number of consecutive cells of the bottom cell's letter ending upward in that column. Inside a maximal block of one letter in the bottom row, these heights form a histogram for that letter, and the number of monochromatic rectangles ending at column `c` is the sum of the minimum heights over all subarrays ending at `c`. A monotone stack finds the previous strictly smaller height `p` for each column in overall linear time, giving `ends[c] = heights[c] * (c - p) + ends[p]`, which is added to the answer for the block's letter. Summing over all rows counts every monochromatic rectangle exactly once, by its bottom-right corner.

## Complexity Analysis

- **Time Complexity:** O(n^2) for the heights and one stack pass per row
- **Space Complexity:** O(n + k)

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

    vector<long long> answer(k, 0);
    vector<int> heights(n, 0), stack(n, 0);
    vector<long long> ends_at(n, 0);

    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            if (i > 0 && grid[i - 1][j] == grid[i][j]) ++heights[j];
            else heights[j] = 1;
        }
        // Maximal blocks of one letter in row i: within a block the
        // heights are a histogram for that letter, and ends_at[c] is
        // the number of monochromatic rectangles whose bottom side
        // lies on row i and whose right side is column c. With p the
        // previous strictly smaller height,
        //   ends_at[c] = heights[c] * (c - p) + ends_at[p].
        for (int l = 0; l < n; ) {
            int r = l;
            while (r + 1 < n && grid[i][r + 1] == grid[i][l]) ++r;
            int top = 0;
            for (int c = l; c <= r; ++c) {
                while (top > 0 && heights[stack[top - 1]] >= heights[c]) --top;
                int p = (top > 0) ? stack[top - 1] : l - 1;
                ends_at[c] = heights[c] * 1LL * (c - p) + (p >= l ? ends_at[p] : 0);
                answer[grid[i][c] - 'A'] += ends_at[c];
                stack[top++] = c;
            }
            l = r + 1;
        }
    }

    for (int i = 0; i < k; ++i) cout << answer[i] << '\n';
    return 0;
}
```
