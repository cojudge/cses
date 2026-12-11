## Approach

Let `d[i][j]` be the edit distance between the first `i` characters of `a` and the first `j` characters of `b`. Base cases: `d[i][0] = i` and `d[0][j] = j`. Otherwise consider the last characters: delete from `a` (`d[i-1][j] + 1`), insert into `a` (`d[i][j-1] + 1`), or match/replace (`d[i-1][j-1]` plus 1 if the characters differ). Take the minimum. The answer is `d[n][m]`; only the previous row is needed.

## Complexity Analysis

- **Time Complexity:** O(n · m)
- **Space Complexity:** O(m)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string a, b;
    cin >> a >> b;
    int n = a.size(), m = b.size();

    vector<int> prev(m + 1), cur(m + 1);
    for (int j = 0; j <= m; j++) prev[j] = j;  // a is empty: insert j characters
    for (int i = 1; i <= n; i++) {
        cur[0] = i;  // b is empty: delete i characters
        for (int j = 1; j <= m; j++) {
            int replaceCost = prev[j - 1] + (a[i - 1] != b[j - 1]);
            cur[j] = min({prev[j] + 1, cur[j - 1] + 1, replaceCost});
        }
        swap(prev, cur);
    }
    cout << prev[m] << '\n';
}
```
