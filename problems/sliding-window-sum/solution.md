## Approach

Generate the values one by one and keep the sum of the current window: add the element that enters and subtract the element that leaves (the one `k` positions earlier, so keep the last `k` values). Xor the sum into the answer once the window is full. Window sums reach `10^7 · 10^9`, and `a · x` reaches `10^18` in the generator, so everything must be 64-bit. Remember that `x[1]` itself is not reduced modulo `c`.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(k) (the code below simply stores all n values)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    long long n, k, x, a, b, c;
    cin >> n >> k >> x >> a >> b >> c;
    // Store the generated values so the element leaving the window can be subtracted.
    vector<long long> value(n);
    for (long long i = 0; i < n; i++) {
        value[i] = x;
        x = (a * x + b) % c;  // a*x <= 10^18 fits in 64 bits
    }
    long long windowSum = 0, answer = 0;
    for (long long i = 0; i < n; i++) {
        windowSum += value[i];
        if (i >= k) windowSum -= value[i - k];
        if (i >= k - 1) answer ^= windowSum;
    }
    cout << answer << '\n';
}
```
