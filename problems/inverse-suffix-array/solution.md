## Approach

Walk through the suffix array, assigning letters in non-decreasing order, which every valid string must satisfy because suffixes are sorted by their first letter. Consider adjacent suffixes `p` and `q` in the array (`p` first). If they get the same letter, their order is decided by the remaining suffixes `p + 1` and `q + 1`, so this is allowed exactly when `p + 1` comes before `q + 1` in the array (the empty suffix counts as the smallest). Otherwise `q` must get the next letter. Increasing the letter only when forced uses the fewest letters possible, and the resulting string has exactly the given suffix array. If more than 26 letters are needed, no answer exists and we print `-1`.

## Complexity Analysis

- **Time Complexity:** O(n)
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
    vector<int> sa(n), position(n + 1);
    for (int i = 0; i < n; i++) {
        cin >> sa[i];
        sa[i]--;
        position[sa[i]] = i;  // rank of suffix sa[i]
    }
    position[n] = -1;  // the empty suffix comes before every other suffix

    // Walk through the suffixes in sorted order. Suffixes p (earlier) and q (next) may share their
    // first letter only if the rest of p sorts before the rest of q; otherwise q needs a larger letter.
    string result(n, '?');
    char letter = 'a';
    result[sa[0]] = letter;
    for (int i = 1; i < n; i++) {
        int p = sa[i - 1], q = sa[i];
        if (position[p + 1] > position[q + 1]) letter++;
        if (letter > 'z') {
            cout << -1 << '\n';
            return 0;
        }
        result[q] = letter;
    }
    cout << result << '\n';
}
```
