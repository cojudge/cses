#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    const int LOG = 18;  // 2^18 > 2*10^5
    vector<vector<int>> jump(LOG, vector<int>(n + 1));
    for (int v = 1; v <= n; v++) cin >> jump[0][v];
    for (int j = 1; j < LOG; j++)
        for (int v = 1; v <= n; v++) jump[j][v] = jump[j - 1][jump[j - 1][v]];
    auto lift = [&](int v, int steps) {
        for (int j = 0; j < LOG; j++)
            if (steps >> j & 1) v = jump[j][v];
        return v;
    };

    // Find the cycles: walk from each unvisited planet, colouring the walk.
    vector<int> cycleId(n + 1, 0), cyclePos(n + 1, 0), cycleLen(n + 1, 0), color(n + 1, 0);
    int cycles = 0;
    for (int s = 1; s <= n; s++) {
        if (color[s]) continue;
        vector<int> walk;
        int v = s;
        while (!color[v]) { color[v] = 1; walk.push_back(v); v = jump[0][v]; }
        if (color[v] == 1) {  // v is on the current walk: a new cycle starts there
            ++cycles;
            int from = find(walk.begin(), walk.end(), v) - walk.begin();
            int len = walk.size() - from;
            for (int i = from; i < (int)walk.size(); i++) {
                cycleId[walk[i]] = cycles;
                cyclePos[walk[i]] = i - from;
                cycleLen[walk[i]] = len;
            }
        }
        for (int u : walk) color[u] = 2;
    }

    // Distance from each planet to its cycle (memoised walk).
    vector<int> toCycle(n + 1, -1);
    for (int v = 1; v <= n; v++) if (cycleId[v]) toCycle[v] = 0;
    for (int s = 1; s <= n; s++) {
        vector<int> walk;
        int v = s;
        while (toCycle[v] < 0) { walk.push_back(v); v = jump[0][v]; }
        for (int i = (int)walk.size() - 1; i >= 0; i--) toCycle[walk[i]] = toCycle[jump[0][walk[i]]] + 1;
    }

    while (q--) {
        int a, b;
        cin >> a >> b;
        long long answer = -1;
        if (!cycleId[b]) {
            // b is in a tree: it must lie on a's way down to the cycle.
            int diff = toCycle[a] - toCycle[b];
            if (diff >= 0 && lift(a, diff) == b) answer = diff;
        } else {
            int entry = lift(a, toCycle[a]);  // first cycle planet reached from a
            if (cycleId[entry] == cycleId[b]) {
                int len = cycleLen[b];
                answer = toCycle[a] + ((cyclePos[b] - cyclePos[entry]) % len + len) % len;
            }
        }
        cout << answer << '\n';
    }
}
