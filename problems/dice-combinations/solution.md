## Approach

Let `ways[s]` be the number of throw sequences with sum `s`, and `ways[0] = 1` (the empty sequence). The last throw is some `d` in 1..6, so `ways[s] = ways[s-1] + ... + ways[s-6]` (ignoring terms with a negative index), taken modulo 10^9+7. The answer is `ways[n]`. Remember to reduce modulo on every addition.

## Complexity Analysis

- **Time Complexity:** O(6n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    const int MOD = 1'000'000'007;
    int n;
    cin >> n;
    vector<int> ways(n + 1, 0);
    ways[0] = 1;  // the empty sequence
    for (int sum = 1; sum <= n; sum++) {
        for (int die = 1; die <= 6 && die <= sum; die++) {
            ways[sum] = (ways[sum] + ways[sum - die]) % MOD;
        }
    }
    cout << ways[n] << '\n';
}
```
