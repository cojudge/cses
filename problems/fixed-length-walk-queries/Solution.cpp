#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m, q;
    cin >> n >> m >> q;
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }

    struct Query { int target; long long steps; int index; };
    vector<vector<Query>> bySource(n + 1);
    for (int i = 0; i < q; i++) {
        int a, b;
        long long x;
        cin >> a >> b >> x;
        bySource[a].push_back({b, x, i});
    }

    vector<char> answer(q, 0);
    // shortest[2 * v + p] = shortest walk from the source to v with length parity p (-1 if none)
    vector<int> shortest(2 * (n + 1));
    for (int source = 1; source <= n; source++) {
        if (bySource[source].empty()) continue;
        fill(shortest.begin(), shortest.end(), -1);
        queue<int> bfs;
        shortest[2 * source] = 0;
        bfs.push(2 * source);
        while (!bfs.empty()) {
            int state = bfs.front();
            bfs.pop();
            int node = state / 2, parity = state % 2;
            for (int next : adj[node]) {
                int nextState = 2 * next + (1 - parity);
                if (shortest[nextState] < 0) {
                    shortest[nextState] = shortest[state] + 1;
                    bfs.push(nextState);
                }
            }
        }
        // A walk can always be lengthened by 2 (go back and forth on an edge).
        for (const Query& query : bySource[source]) {
            int best = shortest[2 * query.target + query.steps % 2];
            answer[query.index] = best >= 0 && best <= query.steps;
        }
    }

    string out;
    for (int i = 0; i < q; i++) out += answer[i] ? "YES\n" : "NO\n";
    cout << out;
}
