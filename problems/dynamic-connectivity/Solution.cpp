#include <bits/stdc++.h>
using namespace std;

// Union-find with union by size and no path compression, so every union can be undone.
struct RollbackDSU {
    vector<int> parent, size;
    vector<pair<int, int>> history;  // (new root, attached root)
    int components;
    explicit RollbackDSU(int n) : parent(n + 1), size(n + 1, 1), components(n) {
        iota(parent.begin(), parent.end(), 0);
    }
    int find(int x) const {
        while (parent[x] != x) x = parent[x];
        return x;
    }
    void unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return;
        if (size[a] < size[b]) swap(a, b);
        parent[b] = a;
        size[a] += size[b];
        components--;
        history.push_back({a, b});
    }
    void rollback(size_t checkpoint) {
        while (history.size() > checkpoint) {
            auto [a, b] = history.back();
            history.pop_back();
            parent[b] = b;
            size[a] -= size[b];
            components++;
        }
    }
};

int times;  // moments 0..k
vector<vector<pair<int, int>>> segment;  // edges alive during the whole node interval

void addInterval(int node, int lo, int hi, int from, int to, pair<int, int> edge) {
    if (to < lo || hi < from) return;
    if (from <= lo && hi <= to) {
        segment[node].push_back(edge);
        return;
    }
    int mid = (lo + hi) / 2;
    addInterval(2 * node, lo, mid, from, to, edge);
    addInterval(2 * node + 1, mid + 1, hi, from, to, edge);
}

void solve(int node, int lo, int hi, RollbackDSU &dsu, vector<int> &answer) {
    size_t checkpoint = dsu.history.size();
    for (auto [a, b] : segment[node]) dsu.unite(a, b);
    if (lo == hi) {
        answer[lo] = dsu.components;
    } else {
        int mid = (lo + hi) / 2;
        solve(2 * node, lo, mid, dsu, answer);
        solve(2 * node + 1, mid + 1, hi, dsu, answer);
    }
    dsu.rollback(checkpoint);  // undo this node's edges before returning
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, k;
    cin >> n >> m >> k;
    times = k + 1;
    segment.assign(4 * times, {});
    map<pair<int, int>, int> aliveSince;  // edge -> moment it appeared
    auto key = [](int a, int b) { return make_pair(min(a, b), max(a, b)); };
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        aliveSince[key(a, b)] = 0;
    }
    for (int moment = 1; moment <= k; moment++) {
        int type, a, b;
        cin >> type >> a >> b;
        if (type == 1) {
            aliveSince[key(a, b)] = moment;
        } else {
            auto it = aliveSince.find(key(a, b));
            if (it->second <= moment - 1) addInterval(1, 0, k, it->second, moment - 1, it->first);
            aliveSince.erase(it);
        }
    }
    for (auto &[edge, since] : aliveSince) addInterval(1, 0, k, since, k, edge);  // alive until the end

    RollbackDSU dsu(n);
    vector<int> answer(times);
    solve(1, 0, k, dsu, answer);
    for (int i = 0; i < times; i++) cout << answer[i] << (i + 1 == times ? '\n' : ' ');
}
