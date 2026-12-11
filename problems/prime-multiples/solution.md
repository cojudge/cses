## Approach

For a nonempty subset `S` of the primes, exactly `floor(n / prod(S))` integers up to `n` are divisible by every prime in `S`. Inclusion-exclusion over all subsets therefore counts the integers divisible by at least one prime: subsets of odd size add their term, even-sized subsets subtract it. Sorting the primes and checking `product > n / p` before multiplying prunes every subset whose product exceeds `n`, so no intermediate product can overflow 64 bits and the huge majority of the `2^k` subsets (for large primes) are never visited.

## Complexity Analysis

- **Time Complexity:** O(number of subsets whose product is at most n), at most O(2^k) for k ≤ 20
- **Space Complexity:** O(k) recursion depth

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    long long n;
    int k;
    if (!(cin >> n >> k)) return 0;
    vector<long long> primes(k);
    for (int i = 0; i < k; ++i) cin >> primes[i];
    sort(primes.begin(), primes.end());

    long long answer = 0;
    // Inclusion-exclusion over subsets: a subset of size s contributes
    // (-1)^(s+1) * floor(n / product). The primes are sorted, so the
    // search prunes as soon as the running product would exceed n
    // (checked by division, before any multiplication can overflow).
    function<void(int, long long, int)> dfs =
        [&](int start, long long product, int taken) {
            for (int i = start; i < k; ++i) {
                if (product > n / primes[i]) break;
                long long p = product * primes[i];
                long long term = n / p;
                if (taken % 2 == 0) answer += term;
                else answer -= term;
                dfs(i + 1, p, taken + 1);
            }
        };
    dfs(0, 1, 0);
    cout << answer << '\n';
    return 0;
}
```
