## Approach

Keep the free-room counts in a segment tree storing the maximum in each segment. To place a group, walk down from the root always preferring the left child whose maximum is at least the group's size; this reaches the leftmost hotel that fits, or reports failure when the root maximum is too small. Then decrease that leaf by the group size and refresh its ancestors.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

struct SegTree {
    int n;
    vector<int> mx;  // mx[v] = most free rooms in the segment of node v

    SegTree(const vector<int> &h) {
        n = (int)h.size();
        mx.assign(4 * n, 0);
        build(1, 0, n - 1, h);
    }

    void build(int v, int l, int r, const vector<int> &h) {
        if (l == r) {
            mx[v] = h[l];
            return;
        }
        int m = (l + r) / 2;
        build(2 * v, l, m, h);
        build(2 * v + 1, m + 1, r, h);
        mx[v] = max(mx[2 * v], mx[2 * v + 1]);
    }

    // Leftmost position with at least `need` free rooms, or -1 if there is none.
    int findFirst(int need) {
        if (mx[1] < need) return -1;
        return findFirst(1, 0, n - 1, need);
    }

    int findFirst(int v, int l, int r, int need) {
        if (l == r) return l;
        int m = (l + r) / 2;
        if (mx[2 * v] >= need) return findFirst(2 * v, l, m, need);
        return findFirst(2 * v + 1, m + 1, r, need);
    }

    void addRooms(int pos, int delta) { update(1, 0, n - 1, pos, delta); }

    void update(int v, int l, int r, int pos, int delta) {
        if (l == r) {
            mx[v] += delta;
            return;
        }
        int m = (l + r) / 2;
        if (pos <= m) update(2 * v, l, m, pos, delta);
        else update(2 * v + 1, m + 1, r, pos, delta);
        mx[v] = max(mx[2 * v], mx[2 * v + 1]);
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    cin >> n >> m;
    vector<int> h(n);
    for (int i = 0; i < n; i++) cin >> h[i];

    SegTree seg(h);
    for (int i = 0; i < m; i++) {
        int need;
        cin >> need;
        int pos = seg.findFirst(need);
        if (pos == -1) {
            cout << 0;
        } else {
            cout << pos + 1;  // hotels are numbered from 1
            seg.addRooms(pos, -need);
        }
        cout << (i + 1 == m ? '\n' : ' ');
    }
}
```
