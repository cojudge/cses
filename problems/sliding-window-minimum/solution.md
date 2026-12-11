## Approach

Maintain a deque of indices whose values strictly increase from front to back. When a new element arrives, pop from the back every index whose value is at least the new one (they can never be a minimum again while the new element is in the window), then push the new index. Pop the front if it has left the window. The front is then the minimum of the current window. Each index is pushed and popped at most once, so the whole pass is linear, which matters with `n = 10^7`.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n) in the worst case

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    long long n, k, x, a, b, c;
    cin >> n >> k >> x >> a >> b >> c;
    // Deque of indices whose values increase from front to back; front = window minimum.
    vector<long long> value(n);
    deque<int> candidates;
    long long answer = 0;
    for (int i = 0; i < n; i++) {
        value[i] = x;
        x = (a * x + b) % c;
        while (!candidates.empty() && value[candidates.back()] >= value[i]) candidates.pop_back();
        candidates.push_back(i);
        if (candidates.front() <= i - k) candidates.pop_front();  // left the window
        if (i >= k - 1) answer ^= value[candidates.front()];
    }
    cout << answer << '\n';
}
```
