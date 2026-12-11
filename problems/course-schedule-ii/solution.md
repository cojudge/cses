## Approach

Build the schedule from the last position backwards. The course placed last can be any course all of whose successors (courses that must follow it) are already placed; repeatedly removing such a sink, always choosing the largest-numbered one, is optimal for the stated objective: at each backward step the chosen course is the least urgent remaining course, so small-numbered courses are committed to early positions as much as the prerequisites allow. A max-heap maintains the current sinks while predecessor lists decrement successor counts, exactly a reverse Kahn topological sort.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n)
- **Space Complexity:** O(n + m)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    vector<vector<int>> predecessors(n + 1);
    vector<int> outRemaining(n + 1, 0);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;  // a before b
        predecessors[b].push_back(a);
        outRemaining[a]++;
    }

    // Build the schedule backwards. A course with no remaining
    // successors can be placed last among the undecided courses;
    // always placing the largest such course last keeps the positions
    // of courses 1, 2, ... as small as possible (a max-heap version of
    // Kahn's algorithm on the reversed graph).
    priority_queue<int> sinks;
    for (int i = 1; i <= n; i++) {
        if (outRemaining[i] == 0) sinks.push(i);
    }
    vector<int> answer(n);
    int pos = n - 1;
    while (!sinks.empty()) {
        int u = sinks.top();
        sinks.pop();
        answer[pos--] = u;
        for (int p : predecessors[u]) {
            if (--outRemaining[p] == 0) sinks.push(p);
        }
    }

    for (int i = 0; i < n; i++) {
        if (i > 0) cout << ' ';
        cout << answer[i];
    }
    cout << '\n';
}
```
