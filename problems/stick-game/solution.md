## Approach

The outcome for heap size `s` depends only on smaller sizes, so compute it bottom-up: size `0` is losing because no move exists, and for `s ≥ 1` the position is winning exactly when removing some allowed `p ≤ s` sticks hands the opponent the losing size `s - p`, and losing when every legal removal hands over a winning size. Filling the table from `1` to `n` therefore classifies every heap size under optimal play.

## Complexity Analysis

- **Time Complexity:** O(nk) worst case for n heap sizes and k moves (the inner search usually stops at the first move to a losing heap)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, k;
    if (!(cin >> n >> k)) return 0;
    vector<int> moves(k);
    for (int i = 0; i < k; ++i) cin >> moves[i];

    // win[s] tells whether the player to move wins with s sticks.
    // A heap of 0 sticks is losing (no move exists); for s >= 1 the
    // position is winning exactly when some allowed removal p <= s
    // leaves a losing heap of size s - p.
    vector<char> win(n + 1, 0);
    string answer;
    answer.reserve(n);
    for (int s = 1; s <= n; ++s) {
        for (int p : moves) {
            if (p <= s && !win[s - p]) {
                win[s] = 1;
                break;
            }
        }
        answer.push_back(win[s] ? 'W' : 'L');
    }
    cout << answer << '\n';
    return 0;
}
```
