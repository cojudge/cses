## Approach

Let `len[i][j]` be the LCS length of the suffixes `a[i..]` and `b[j..]`. If `a[i] == b[j]` then `len[i][j] = 1 + len[i+1][j+1]`, otherwise it is `max(len[i+1][j], len[i][j+1])`. Starting from `(0, 0)` walk forward: when the elements match take them, otherwise move in the direction with the larger value. This reconstructs a subsequence in the correct order directly. Since several subsequences may exist, the judge uses a checker that verifies the printed sequence.

## Complexity Analysis

- **Time Complexity:** O(n · m)
- **Space Complexity:** O(n · m)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<int> a(n), b(m);
    for (int& v : a) cin >> v;
    for (int& v : b) cin >> v;

    // len[i][j] = LCS length of suffixes a[i..] and b[j..]
    vector<vector<int>> len(n + 1, vector<int>(m + 1, 0));
    for (int i = n - 1; i >= 0; i--) {
        for (int j = m - 1; j >= 0; j--) {
            if (a[i] == b[j]) len[i][j] = 1 + len[i + 1][j + 1];
            else len[i][j] = max(len[i + 1][j], len[i][j + 1]);
        }
    }

    cout << len[0][0] << '\n';
    int i = 0, j = 0;
    vector<int> subsequence;
    while (i < n && j < m) {
        if (a[i] == b[j]) {
            subsequence.push_back(a[i]);
            i++, j++;
        } else if (len[i + 1][j] >= len[i][j + 1]) {
            i++;
        } else {
            j++;
        }
    }
    for (size_t k = 0; k < subsequence.size(); k++) {
        cout << subsequence[k] << (k + 1 < subsequence.size() ? ' ' : '\n');
    }
    if (subsequence.empty()) cout << '\n';
}
```
