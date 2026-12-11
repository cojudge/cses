## Approach

Count the complement: strings of length `n` that avoid the pattern, subtracted from all `26^n` strings. Avoidance is tracked with the KMP automaton of the pattern, whose state is the length of the longest pattern prefix that is a suffix of the string built so far; transitions for all 26 letters are precomputed from the prefix function by falling back along border links on a mismatch. A dynamic program over positions and states counts avoiding strings (transitions that would complete the pattern are dropped), and the answer is `26^n` minus the avoiding count, modulo `1000000007`. The fallback transitions matter for patterns with self-overlap, such as `ABABAB`.

## Complexity Analysis

- **Time Complexity:** O(n · m · 26)
- **Space Complexity:** O(m · 26)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    const long long MOD = 1000000007LL;
    int n;
    string pattern;
    if (!(cin >> n)) return 0;
    cin >> pattern;
    int m = (int)pattern.size();

    // Prefix function of the pattern.
    vector<int> pi(m, 0);
    for (int i = 1; i < m; i++) {
        int j = pi[i - 1];
        while (j > 0 && pattern[i] != pattern[j]) j = pi[j - 1];
        if (pattern[i] == pattern[j]) j++;
        pi[i] = j;
    }

    // go[state][c] = new matched-prefix length after appending letter c
    // in automaton state `state`; the value m means the pattern occurs.
    vector<array<int, 26>> go(m);
    for (int state = 0; state < m; state++) {
        for (int c = 0; c < 26; c++) {
            char ch = char('A' + c);
            int j = state;
            while (j > 0 && pattern[j] != ch) j = pi[j - 1];
            if (pattern[j] == ch) j++;
            go[state][c] = j;
        }
    }

    // dp[state] = number of strings built so far that avoid the pattern
    // and whose longest pattern-prefix suffix has length `state`.
    vector<long long> dp(m, 0), ndp(m, 0);
    dp[0] = 1;
    for (int len = 0; len < n; len++) {
        fill(ndp.begin(), ndp.end(), 0);
        for (int state = 0; state < m; state++) {
            if (dp[state] == 0) continue;
            for (int c = 0; c < 26; c++) {
                int ns = go[state][c];
                if (ns < m) {
                    ndp[ns] = (ndp[ns] + dp[state]) % MOD;
                }
            }
        }
        dp.swap(ndp);
    }
    long long avoid = 0;
    for (long long v : dp) avoid = (avoid + v) % MOD;

    long long total = 1;
    for (int i = 0; i < n; i++) total = total * 26 % MOD;

    cout << (total - avoid + MOD) % MOD << '\n';
}
```
