## Approach

Look at the top row. State `wide[i]`: a tower of height `i` whose top row is covered by one block spanning both columns (that block may continue below). State `split[i]`: the two columns are separated at the top, so the top row has two different blocks. Going from height `i` to `i+1` you can start new blocks or extend the current ones: `wide[i+1] = 2·wide[i] + split[i]` and `split[i+1] = wide[i] + 4·split[i]`, with `wide[1] = split[1] = 1`. The answer for `n` is `wide[n] + split[n]`. Precompute all values up to 10^6 once and answer each query in O(1).

## Complexity Analysis

- **Time Complexity:** O(N + t) with N = 10^6
- **Space Complexity:** O(N)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    const int MOD = 1'000'000'007;
    const int MAX_N = 1'000'000;

    // wide[i]: top row is one block over both columns; split[i]: two separate blocks
    vector<long long> wide(MAX_N + 1), split(MAX_N + 1);
    wide[1] = split[1] = 1;
    for (int i = 1; i < MAX_N; i++) {
        wide[i + 1] = (2 * wide[i] + split[i]) % MOD;
        split[i + 1] = (wide[i] + 4 * split[i]) % MOD;
    }

    int t;
    cin >> t;
    while (t--) {
        int n;
        cin >> n;
        cout << (wide[n] + split[n]) % MOD << '\n';
    }
}
```
