## Approach

Let the net flow across the cut after column `j` on the top row be `x`; conservation in each column then forces the bottom-row flow and the vertical flow in the column. The total horizontal flow across the cut is not free: it equals the column prefix surplus, so only its split between the two rows (the state `x`) is a choice. The DP value as a function of `x` is convex piecewise-linear and is maintained with the slope trick: passing a column inf-convolves it with `|x - z|` (clamping slopes to `[-1, 1]`, i.e. keeping only the innermost breakpoints), shifts it by the top cell's surplus, and adds the outgoing top and bottom flow costs `|x|` and `|x - prefix surplus|`. Starting from fictitious boundary flows costing `2|x|` makes the first column act as if the incoming flow were fixed to zero.

## Complexity Analysis

- **Time Complexity:** O(n log n) for the heap operations (the clamped heaps stay tiny, so this is effectively linear)
- **Space Complexity:** O(n) worst case for the heaps (in fact O(1) breakpoints survive each clamp)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

// Slope-trick DP over columns. The state after a column is the net
// top-row flow x across the cut to the next column (the bottom-row
// flow is then forced by the column prefix surplus). The DP value
// f(x) is convex piecewise-linear, maintained by two heaps.
struct SlopeTrick {
    priority_queue<long long> low;
    priority_queue<long long, vector<long long>, greater<long long>> high;
    long long add_low = 0, add_high = 0, best = 0;

    void add_abs(long long a) {
        low.push(a - add_low);
        high.push(a - add_high);
        long long mx = low.top() + add_low;
        low.pop();
        long long mn = high.top() + add_high;
        high.pop();
        if (mx > mn) {
            best += mx - mn;
            low.push(mn - add_low);
            high.push(mx - add_high);
        } else {
            low.push(mx - add_low);
            high.push(mn - add_high);
        }
    }

    // Inf-convolution with |x - z|: keep only the innermost
    // breakpoint on each side (slopes clamp to [-1, 1]).
    void clamp() {
        if (!low.empty()) {
            long long mx = low.top() + add_low;
            low = priority_queue<long long>();
            low.push(mx - add_low);
        }
        if (!high.empty()) {
            long long mn = high.top() + add_high;
            high = priority_queue<long long, vector<long long>, greater<long long>>();
            high.push(mn - add_high);
        }
    }

    void shift(long long t) {
        add_low += t;
        add_high += t;
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    vector<long long> top(n), bottom(n);
    for (int i = 0; i < n; ++i) cin >> top[i];
    for (int i = 0; i < n; ++i) cin >> bottom[i];

    // Fictitious boundary flows before the first column cost 2|x|;
    // the first column's inf-convolution then acts exactly like
    // fixing the incoming flow to zero.
    SlopeTrick st;
    st.add_abs(0);
    st.add_abs(0);
    long long prefix_surplus = 0;
    for (int j = 0; j < n; ++j) {
        long long t = top[j] - 1;
        long long b = bottom[j] - 1;
        prefix_surplus += t + b;
        st.clamp();
        st.shift(t);
        st.add_abs(0);
        st.add_abs(prefix_surplus);
    }
    cout << st.best << '\n';
    return 0;
}
```
