## Approach

In the optimal solution every element is raised exactly to the maximum of the elements before it in the range, so the answer is (sum of prefix maxima over `[a, b]`) − (sum of `x[a..b]`). Starting at `a`, the prefix maximum stays `x[a]` until the next strictly larger element, then stays at that element's value, and so on; the range splits into blocks with constant prefix maximum. Sweep `a` from right to left with a monotonic stack holding the starts of these blocks, popping elements absorbed by `x[a]`. Store with each stack entry the cumulative sum of value × length of the complete blocks above it. A query binary-searches the block containing `b`, adds the cumulative sum of the complete blocks before it and the partial block up to `b`. Answers reach about `2·10^14`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n + q log n)
- **Space Complexity:** O(n + q)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<long long> x(n + 2), prefix(n + 1, 0);
    for (int i = 1; i <= n; i++) {
        cin >> x[i];
        prefix[i] = prefix[i - 1] + x[i];
    }
    vector<vector<pair<int, int>>> byStart(n + 1);  // (b, query index)
    for (int i = 0; i < q; i++) {
        int a, b;
        cin >> a >> b;
        byStart[a].push_back({b, i});
    }

    // Sweep a from n down to 1. The stack holds the starts of the "prefix maximum blocks"
    // of the array starting at a: block j begins at start[j] and its maximum is x[start[j]].
    // stack[0] is the rightmost block, stack.back() the block starting at a.
    // blockSum[j] = sum over blocks 1..j of (block value * block length); block 0 (the last
    // one, running to the end of the array) is handled separately when a query reaches it.
    vector<int> stack;
    vector<long long> blockSum;  // blockSum[j] for stack position j (blockSum[0] = 0)
    vector<long long> answer(q);
    for (int a = n; a >= 1; a--) {
        while (!stack.empty() && x[stack.back()] <= x[a]) {  // absorbed into a's block
            stack.pop_back();
            blockSum.pop_back();
        }
        if (stack.empty()) blockSum.push_back(0);
        else blockSum.push_back(blockSum.back() + x[a] * (stack.back() - a));  // a's block ends before stack.back()
        stack.push_back(a);

        for (auto [b, id] : byStart[a]) {
            // Find the block containing b: the deepest stack entry with start <= b.
            int lo = 0, hi = (int)stack.size() - 1;
            while (lo < hi) {
                int mid = (lo + hi) / 2;
                if (stack[mid] <= b) hi = mid;
                else lo = mid + 1;
            }
            // Blocks above lo are complete; block lo is cut at b.
            long long maxima = blockSum.back() - blockSum[lo] + x[stack[lo]] * (b - stack[lo] + 1);
            answer[id] = maxima - (prefix[b] - prefix[a - 1]);
        }
    }
    for (long long v : answer) cout << v << '\n';
}
```
