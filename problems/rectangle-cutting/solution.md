## Approach

Let `f[a][b]` be the minimum number of cuts for an `a × b` rectangle. If `a == b` it is already a square and `f = 0`. Otherwise the first cut splits the rectangle into two smaller ones, either `a1 × b` and `(a-a1) × b`, or `a × b1` and `a × (b-b1)`, so `f[a][b] = 1 + min(f[first part] + f[second part])` over all cut positions. The greedy of repeatedly cutting off the largest square is not optimal (e.g. 13 × 11 is cheaper otherwise), so the full DP is needed.

## Complexity Analysis

- **Time Complexity:** O(a · b · (a + b))
- **Space Complexity:** O(a · b)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    int a, b;
    cin >> a >> b;
    const int INF = INT_MAX / 2;
    vector<vector<int>> moves(a + 1, vector<int>(b + 1, INF));
    for (int h = 1; h <= a; h++) {
        for (int w = 1; w <= b; w++) {
            if (h == w) {
                moves[h][w] = 0;  // already a square
                continue;
            }
            for (int cut = 1; cut < h; cut++) {  // horizontal cut
                moves[h][w] = min(moves[h][w], moves[cut][w] + moves[h - cut][w] + 1);
            }
            for (int cut = 1; cut < w; cut++) {  // vertical cut
                moves[h][w] = min(moves[h][w], moves[h][cut] + moves[h][w - cut] + 1);
            }
        }
    }
    cout << moves[a][b] << '\n';
}
```
