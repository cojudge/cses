## Approach

If the row starts at `a`, the visible buildings are `a`, then the first building after `a` that is strictly taller, then the first one after that which is strictly taller still, and so on. So the answer is the length of this chain restricted to indices `≤ b`. Process the queries offline by decreasing `a` while keeping a monotonic stack. When adding building `a`, pop every building that is not taller than it; the stack then holds exactly this chain, with indices increasing from the top. A query `(a, b)` binary-searches how many stack entries have index `≤ b`. (Binary lifting along the "next strictly taller" links also works online.)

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
    vector<long long> h(n + 1);
    for (int i = 1; i <= n; i++) cin >> h[i];
    // Group the queries by their left end.
    vector<vector<pair<int, int>>> byStart(n + 1);  // (b, query index)
    for (int i = 0; i < q; i++) {
        int a, b;
        cin >> a >> b;
        byStart[a].push_back({b, i});
    }

    // Sweep a from right to left. After processing a, the stack holds exactly the buildings
    // visible from the left when the row starts at a: from the top, a and then each next
    // strictly taller building. Their indices increase from the top of the stack downwards.
    vector<int> stack;  // stack.back() is the top
    vector<int> answer(q);
    for (int a = n; a >= 1; a--) {
        while (!stack.empty() && h[stack.back()] <= h[a]) stack.pop_back();  // hidden behind a
        stack.push_back(a);
        for (auto [b, id] : byStart[a]) {
            // Count stack entries with index <= b; they form a contiguous run at the top.
            int lo = 0, hi = (int)stack.size() - 1;  // find the deepest entry with index <= b
            while (lo < hi) {
                int mid = (lo + hi) / 2;
                if (stack[mid] <= b) hi = mid;
                else lo = mid + 1;
            }
            answer[id] = (int)stack.size() - lo;
        }
    }
    for (int v : answer) cout << v << '\n';
}
```
