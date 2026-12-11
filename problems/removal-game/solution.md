## Approach

Let `diff[l][r]` be the best value of (current player's score minus the opponent's score) when only `x[l..r]` remains. With one number, `diff = x[l]`. Otherwise the player takes an end and the opponent then faces the rest: `diff[l][r] = max(x[l] - diff[l+1][r], x[r] - diff[l][r-1])`. If `S` is the total of all numbers, player 1's score is `(S + diff[0][n-1]) / 2`. Iterate by increasing interval length and keep a single row. Use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n^2)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> x(n);
    long long total = 0;
    for (auto& v : x) {
        cin >> v;
        total += v;
    }

    // diff[l] = best (mine - opponent's) difference on x[l .. l + length - 1]
    vector<long long> diff(x);  // length 1
    for (int length = 2; length <= n; length++) {
        for (int l = 0; l + length <= n; l++) {
            int r = l + length - 1;
            // diff[l] currently holds [l, r-1]; diff[l+1] holds [l+1, r]
            diff[l] = max(x[l] - diff[l + 1], x[r] - diff[l]);
        }
    }
    cout << (total + diff[0]) / 2 << '\n';
}
```
