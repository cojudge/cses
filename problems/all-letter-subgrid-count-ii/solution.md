## Approach

Fix the top and bottom rows of a horizontal strip and summarise each column by the bitmask of letters occurring in that column within the strip (built incrementally as the bottom row grows). Sweeping the right side `j`, maintain for every letter its last column at most `j` whose mask contains it; a rectangle in the strip ending at `j` contains all letters exactly when its left side is at most the minimum of those lasts, giving `min + 1` choices for the left side. The current minimum and how many letters attain it are maintained while updating the lasts from each column mask, recomputing the minimum over the complement mask only when every minimising letter was just updated.

## Complexity Analysis

- **Time Complexity:** O(n^3) strips/columns steps, each updating the letters present in one column mask (at most `k` of them)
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

    const unsigned int full_mask = (k == 32) ? 0xFFFFFFFFu : ((1u << k) - 1u);
    long long answer = 0;
    vector<unsigned int> mask_col(n);
    int last[26];

    // Fix the top and bottom rows of a strip. mask_col[j] is the set
    // of letters in column j within the strip. Sweeping the right
    // side j, last[c] is the last column <= j containing letter c.
    // A rectangle in this strip ending at column j contains all
    // letters iff its left side is at most min_c last[c], giving
    // min_c last[c] + 1 choices for the left side.
    for (int top = 0; top < n; ++top) {
        fill(mask_col.begin(), mask_col.end(), 0u);
        for (int bottom = top; bottom < n; ++bottom) {
            for (int j = 0; j < n; ++j) {
                mask_col[j] |= 1u << (grid[bottom][j] - 'A');
            }
            for (int c = 0; c < k; ++c) last[c] = -1;
            int cur_min = -1;
            int min_cnt = k;
            for (int j = 0; j < n; ++j) {
                unsigned int mask = mask_col[j];
                unsigned int mm = mask;
                while (mm != 0) {
                    int b = __builtin_ctz(mm);
                    mm &= mm - 1;
                    if (b >= k) continue;
                    if (last[b] == cur_min) --min_cnt;
                    last[b] = j;
                }
                if (min_cnt == 0) {
                    if (mask == full_mask) {
                        cur_min = j;
                        min_cnt = k;
                    } else {
                        unsigned int complement = full_mask & ~mask;
                        int new_min = INT_MAX;
                        int cnt = 0;
                        while (complement != 0) {
                            int b = __builtin_ctz(complement);
                            complement &= complement - 1;
                            int v = last[b];
                            if (v < new_min) {
                                new_min = v;
                                cnt = 1;
                            } else if (v == new_min) {
                                ++cnt;
                            }
                        }
                        cur_min = new_min;
                        min_cnt = cnt;
                    }
                }
                if (cur_min >= 0) answer += cur_min + 1LL;
            }
        }
    }
    cout << answer << '\n';
    return 0;
}
```
