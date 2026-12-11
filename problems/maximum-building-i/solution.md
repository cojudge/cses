## Approach

Fix the bottom row of the building. For each column, its height is the number of consecutive empty squares ending upward in that column (reset by a tree), so every all-empty rectangle with this bottom row is a rectangle in the histogram of these heights. A monotone increasing stack (with a zero-height sentinel) finds, for each column popped, the widest rectangle of its height; the maximum over all columns and rows is the answer. Each row's histogram is processed in linear time.

## Complexity Analysis

- **Time Complexity:** O(nm) for updating heights and scanning each row's histogram
- **Space Complexity:** O(m)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;

    vector<int> heights(m, 0), stack(m + 1, 0);
    long long best = 0;
    string row;
    for (int i = 0; i < n; ++i) {
        cin >> row;
        for (int j = 0; j < m; ++j) {
            heights[j] = (row[j] == '.') ? heights[j] + 1 : 0;
        }
        // Largest rectangle in the histogram of this row, with a
        // zero-height sentinel column at the end.
        int top = 0;
        for (int j = 0; j <= m; ++j) {
            int cur = (j == m) ? 0 : heights[j];
            while (top > 0 && heights[stack[top - 1]] > cur) {
                int height = heights[stack[--top]];
                int left = (top > 0) ? stack[top - 1] : -1;
                long long area = 1LL * height * (j - left - 1);
                best = max(best, area);
            }
            if (j < m) stack[top++] = j;
        }
    }
    cout << best << '\n';
    return 0;
}
```
