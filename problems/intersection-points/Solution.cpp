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
