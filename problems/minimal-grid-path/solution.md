## Approach

Every path to a square on anti-diagonal `d` (where `r + c = d`) has the same length, so we can build the answer one diagonal at a time. Keep the set of squares on the current diagonal that are reachable by a path spelling the best prefix so far. For the next diagonal, look at all squares reachable by one move from this set, find the smallest letter among them, append it, and keep only the squares holding that letter. Ties are kept together, which avoids the mistake of a plain greedy walk. Mark squares to avoid inserting duplicates in the set.

## Complexity Analysis

- **Time Complexity:** O(n^2)
- **Space Complexity:** O(n^2) for the grid (O(n) extra for the frontier)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<string> grid(n);
    for (auto& row : grid) cin >> row;

    string answer(1, grid[0][0]);
    vector<int> frontier = {0};          // row indices of the current diagonal's good squares
    vector<char> queued(n, 0);           // dedupe for the next frontier
    for (int diag = 1; diag <= 2 * n - 2; diag++) {
        // candidate squares on this diagonal: one step right or down from the frontier
        vector<int> candidates;
        char smallest = 'Z' + 1;
        for (int r : frontier) {
            int c = diag - 1 - r;
            for (int step = 0; step < 2; step++) {
                int nr = r + step, nc = c + 1 - step;  // step 0: right, step 1: down
                if (nr >= n || nc >= n) continue;
                smallest = min(smallest, grid[nr][nc]);
                candidates.push_back(nr);
            }
        }
        vector<int> next;
        for (int r : candidates) {
            int c = diag - r;
            if (grid[r][c] == smallest && !queued[r]) {
                queued[r] = 1;
                next.push_back(r);
            }
        }
        for (int r : next) queued[r] = 0;
        answer.push_back(smallest);
        frontier = move(next);
    }
    cout << answer << '\n';
}
```
