## Approach

Build the prefix function `pi` of the pattern, where `pi[i]` is the length of the longest proper border of the pattern prefix ending at `i`. Then scan the text once while maintaining `j`, the length of the longest pattern prefix matched ending at the current position. On a mismatch, fall back to `pi[j - 1]` and retry instead of restarting, which keeps the scan linear (this matters for texts and patterns made almost entirely of one repeated character). After a full match, continue from `pi[m - 1]` so that overlapping occurrences are counted as well.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(m)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string text, pattern;
    if (!(cin >> text)) return 0;
    cin >> pattern;
    int n = (int)text.size(), m = (int)pattern.size();

    // pi[i] = length of the longest proper border of pattern[0..i].
    vector<int> pi(m, 0);
    for (int i = 1; i < m; i++) {
        int j = pi[i - 1];
        while (j > 0 && pattern[i] != pattern[j]) j = pi[j - 1];
        if (pattern[i] == pattern[j]) j++;
        pi[i] = j;
    }

    // Scan the text once, keeping j = length of the longest pattern
    // prefix that ends at the current position. On a mismatch, fall back
    // through the border chain instead of rescanning text characters.
    long long count = 0;
    int j = 0;
    for (int i = 0; i < n; i++) {
        while (j > 0 && text[i] != pattern[j]) j = pi[j - 1];
        if (text[i] == pattern[j]) j++;
        if (j == m) {
            count++;
            j = pi[j - 1];  // overlapping occurrences may still follow
        }
    }
    cout << count << '\n';
}
```
