## Approach

Sweep a vertical line from left to right over the events. A horizontal segment at height `y` becomes active at `x1` and inactive after `x2`. A vertical segment at `x` from `y1` to `y2` crosses exactly the horizontal segments that are active at `x` and have `y1 ≤ y ≤ y2`. Keep the active heights in a Fenwick tree indexed by `y` (shifted to be positive), so each vertical segment is answered by a range-count query. Events with equal `x` are processed as insertions, then queries, then removals. The guarantee that endpoints never lie on other segments means that tie order never actually matters. Up to `5·10^4 × 5·10^4` crossings are possible, so the counter must be 64-bit.

## Complexity Analysis

- **Time Complexity:** O(n log n + C), where C = 2·10^6 is the coordinate range of the Fenwick tree
- **Space Complexity:** O(n + C)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

const int OFFSET = 1'000'001;          // maps y in [-1e6, 1e6] to [1, 2e6+1]
const int TREE_SIZE = 2'000'002;

struct Fenwick {
    vector<int> tree;
    Fenwick() : tree(TREE_SIZE + 1, 0) {}
    void add(int y, int delta) {
        for (int i = y + OFFSET; i <= TREE_SIZE; i += i & -i) tree[i] += delta;
    }
    long long countUpTo(int y) const {
        long long total = 0;
        for (int i = y + OFFSET; i > 0; i -= i & -i) total += tree[i];
        return total;
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    enum { INSERT = 0, QUERY = 1, REMOVE = 2 };  // order of events with equal x
    struct Event { int x, type, a, b; };
    vector<Event> events;
    events.reserve(2 * n);
    for (int i = 0; i < n; i++) {
        int x1, y1, x2, y2;
        cin >> x1 >> y1 >> x2 >> y2;
        if (y1 == y2) {                       // horizontal
            events.push_back({x1, INSERT, y1, 0});
            events.push_back({x2, REMOVE, y1, 0});
        } else {                              // vertical
            events.push_back({x1, QUERY, y1, y2});
        }
    }
    sort(events.begin(), events.end(), [](const Event& p, const Event& q) {
        return p.x != q.x ? p.x < q.x : p.type < q.type;
    });

    Fenwick active;  // heights of horizontal segments crossing the sweep line
    long long intersections = 0;
    for (const Event& e : events) {
        if (e.type == INSERT) active.add(e.a, 1);
        else if (e.type == REMOVE) active.add(e.a, -1);
        else intersections += active.countUpTo(e.b) - active.countUpTo(e.a - 1);
    }
    cout << intersections << '\n';
}
```
