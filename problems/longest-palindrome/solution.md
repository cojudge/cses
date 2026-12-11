## Approach

Manacher's algorithm computes, for every possible centre, the radius of the longest palindrome around it in total linear time. Odd palindromes (centres on characters) and even palindromes (centres between characters) are handled in two passes. Each pass remembers the rightmost palindrome found so far: a centre inside that range inherits a radius from its mirror image, and only the part sticking out of the range is expanded by direct comparison. The largest radius over both passes gives a longest palindromic substring, which is then printed.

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

    string s;
    if (!(cin >> s)) return 0;
    int n = (int)s.size();

    int bestStart = 0, bestLen = 1;

    // Odd palindromes: d1[i] = number of odd palindromes centred at i,
    // i.e. the longest such palindrome has radius d1[i] - 1 and length
    // 2 * d1[i] - 1, starting at i - d1[i] + 1. Palindromes already
    // inside the rightmost covered range [l, r] are reused through their
    // mirror images instead of being re-expanded.
    vector<int> d1(n);
    for (int i = 0, l = 0, r = -1; i < n; i++) {
        int k = (i > r) ? 1 : min(d1[l + r - i], r - i + 1);
        while (i - k >= 0 && i + k < n && s[i - k] == s[i + k]) k++;
        d1[i] = k--;
        if (i + k > r) {
            l = i - k;
            r = i + k;
        }
        int len = 2 * d1[i] - 1;
        if (len > bestLen) {
            bestLen = len;
            bestStart = i - d1[i] + 1;
        }
    }

    // Even palindromes: d2[i] = number of even palindromes centred
    // between i - 1 and i, i.e. the longest has length 2 * d2[i] and
    // starts at i - d2[i].
    vector<int> d2(n);
    for (int i = 0, l = 0, r = -1; i < n; i++) {
        int k = (i > r) ? 0 : min(d2[l + r - i + 1], r - i + 1);
        while (i - k - 1 >= 0 && i + k < n && s[i - k - 1] == s[i + k]) k++;
        d2[i] = k--;
        if (i + k > r) {
            l = i - k - 1;
            r = i + k;
        }
        int len = 2 * d2[i];
        if (len > bestLen) {
            bestLen = len;
            bestStart = i - d2[i];
        }
    }

    cout << s.substr(bestStart, bestLen) << '\n';
}
```
