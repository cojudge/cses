## Approach

For a square ending at `(i, j)` to contain a given letter, its side must reach the nearest occurrence of that letter up-left of `(i, j)`; the side needed for that letter is one plus their Chebyshev distance. That distance for all cells and one letter at a time satisfies a simple DP over the three predecessors (above, left, diagonally above-left), and taking the maximum of the needed sides over all `k` letters gives the smallest square ending at `(i, j)` containing every letter (or reports impossibility early if some letter never occurs). Every larger square ending at the same corner also contains all letters, contributing `lim - need + 1` squares where `lim = min(i, j) + 1`.

## Complexity Analysis

- **Time Complexity:** O(k n^2) for the per-letter distance transforms
- **Space Complexity:** O(n^2) for the per-cell maxima (plus O(n) rolling rows)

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

    vector<char> present(k, 0);
    for (auto& row : grid)
        for (char ch : row)
            if (ch - 'A' < k) present[ch - 'A'] = 1;
    for (bool p : present) {
        if (!p) {
            cout << 0 << '\n';
            return 0;
        }
    }

    // best[i*n+j] = side length of the smallest square ending at
    // (i, j) that contains every letter seen so far. For one letter
    // at a time, dist is the Chebyshev distance to its nearest
    // occurrence up-left (0 on the letter itself): the minimum over
    // the three predecessors plus one, which is exactly the side
    // length minus one needed to reach an occurrence.
    const int INF = n + 5;
    vector<int> best(n * n, 1);
    vector<int> prev_dist(n, INF), cur_dist(n, INF);
    for (int letter = 0; letter < k; ++letter) {
        fill(prev_dist.begin(), prev_dist.end(), INF);
        for (int i = 0; i < n; ++i) {
            for (int j = 0; j < n; ++j) {
                int d;
                if (grid[i][j] - 'A' == letter) {
                    d = 0;
                } else {
                    int m = prev_dist[j];
                    if (j > 0) m = min(m, cur_dist[j - 1]);
                    if (i > 0 && j > 0) m = min(m, prev_dist[j - 1]);
                    d = (m >= INF) ? INF : m + 1;
                }
                cur_dist[j] = d;
                int side = d + 1;
                int cell = i * n + j;
                if (side > best[cell]) best[cell] = side;
            }
            prev_dist.swap(cur_dist);
        }
    }

    long long answer = 0;
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            int lim = min(i, j) + 1;
            int need = best[i * n + j];
            if (need <= lim) answer += lim - need + 1;
        }
    }
    cout << answer << '\n';
    return 0;
}
```
