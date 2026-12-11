## Approach

Fix one letter. A valid subgrid is exactly a pair of columns in which the letter appears in at least two different rows, so sweep the rows top to bottom while remembering, for each column `c`, the bitset of columns `c2 > c` that have already co-occurred with `c` in an earlier row. For the current row, its letter positions as a bitset are intersected with these remembered pair sets: any common bit is a repeated column pair and hence a valid subgrid. If no repeat occurs, the current row's pairs are added to the remembered sets. Each letter is handled independently, and the bitsets keep the total work far below enumerating row or column pairs explicitly.

## Complexity Analysis

- **Time Complexity:** O(k · n^2 / 64) words-level operations in the worst case, typically much less with early exits
- **Space Complexity:** O(n^2 / 64) per letter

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
    for (auto& row : grid) cin >> row;

    int words = (n + 63) / 64;
    vector<unsigned long long> mask(words);
    vector<int> pos(n);

    // Bits of a row mask at columns strictly greater than c.
    auto aboveMask = [](unsigned long long word, int w, int c, int startWord) {
        if (w != startWord) return word;
        int off = c & 63;
        return off == 63 ? 0ULL : word & (~0ULL << (off + 1));
    };

    for (int letter = 0; letter < k; letter++) {
        char ch = char('A' + letter);
        // seen[c * words + w]: bit c2 means some earlier row contained
        // this letter in both columns c and c2.
        vector<unsigned long long> seen((size_t)n * words, 0ULL);
        bool found = false;
        for (int r = 0; r < n && !found; r++) {
            fill(mask.begin(), mask.end(), 0ULL);
            int pc = 0;
            for (int c = 0; c < n; c++) {
                if (grid[r][c] == ch) {
                    pos[pc++] = c;
                    mask[c >> 6] |= 1ULL << (c & 63);
                }
            }
            // A repeated column pair gives the four corners.
            for (int t = 0; t < pc && !found; t++) {
                int c = pos[t];
                int startWord = c >> 6;
                for (int w = startWord; w < words; w++) {
                    if (seen[(size_t)c * words + w] & aboveMask(mask[w], w, c, startWord)) {
                        found = true;
                        break;
                    }
                }
            }
            if (found) break;
            // Record this row's column pairs for the rows below.
            for (int t = 0; t < pc; t++) {
                int c = pos[t];
                int startWord = c >> 6;
                for (int w = startWord; w < words; w++) {
                    seen[(size_t)c * words + w] |= aboveMask(mask[w], w, c, startWord);
                }
            }
        }
        cout << (found ? "YES\n" : "NO\n");
    }
}
```
