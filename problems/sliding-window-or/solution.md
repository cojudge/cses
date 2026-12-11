## Approach

Or has no inverse, so a running value cannot drop the leaving element. Instead, simulate the window as a queue built from two stacks where every stack entry also stores the or of the entries below it. Pushing goes to the back stack; popping takes from the front stack, and when that is empty the back stack is moved over while recomputing the running ors. The or of the whole window is the or of the two top running values. Each element moves between the stacks at most once, so operations are amortised O(1). (Another option: split the array into blocks of length `k`; every window is a suffix of one block plus a prefix of the next.)

## Complexity Analysis

- **Time Complexity:** O(n) amortised
- **Space Complexity:** O(k)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

// A queue built from two stacks. Each stack entry stores the or of itself and everything below it,
// so the or of the whole queue is (top of front stack) | (top of back stack).
struct OrQueue {
    vector<pair<long long, long long>> front, back;  // (value, or of stack up to here)
    void push(long long v) {
        long long below = back.empty() ? 0 : back.back().second;
        back.push_back({v, below | v});
    }
    void pop() {
        if (front.empty()) {  // move everything over, recomputing the running ors
            while (!back.empty()) {
                long long v = back.back().first;
                back.pop_back();
                long long below = front.empty() ? 0 : front.back().second;
                front.push_back({v, below | v});
            }
        }
        front.pop_back();
    }
    long long query() const {
        return (front.empty() ? 0 : front.back().second) | (back.empty() ? 0 : back.back().second);
    }
};

int main() {
    long long n, k, x, a, b, c;
    cin >> n >> k >> x >> a >> b >> c;
    OrQueue window;
    long long answer = 0;
    for (long long i = 0; i < n; i++) {
        window.push(x);
        x = (a * x + b) % c;
        if (i >= k) window.pop();
        if (i >= k - 1) answer ^= window.query();
    }
    cout << answer << '\n';
}
```
