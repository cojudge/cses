## Approach

If a maximum sum `S` is achievable, any larger value is too, so binary search the smallest feasible `S`. To test a candidate, scan the array and cut greedily: extend the current part while its sum stays at most `S`, otherwise start a new part; the candidate works if at most `k` parts are used (extra parts can always be split further because `k ≤ n`). The search range is from the largest element to the total sum (up to 2·10^14, so 64-bit integers are required).

## Complexity Analysis

- **Time Complexity:** O(n log(sum of x))
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<long long> x(n);
    long long largest = 0, total = 0;
    for (auto& v : x) {
        cin >> v;
        largest = max(largest, v);
        total += v;
    }

    // Can the array be cut into at most k parts, each with sum <= limit?
    auto feasible = [&](long long limit) {
        int parts = 1;
        long long current = 0;
        for (long long v : x) {
            if (current + v > limit) {   // start a new part with this element
                parts++;
                current = 0;
            }
            current += v;
        }
        return parts <= k;
    };

    long long low = largest, high = total;   // the answer lies between the biggest element and the total
    while (low < high) {
        long long mid = low + (high - low) / 2;
        if (feasible(mid)) high = mid; else low = mid + 1;
    }
    cout << low << '\n';
    return 0;
}
```
