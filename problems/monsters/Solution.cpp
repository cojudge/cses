#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<string> grid(n);
    for (auto &row : grid) cin >> row;

    const int INF = INT_MAX;
    const int dr[4] = {-1, 1, 0, 0}, dc[4] = {0, 0, -1, 1};
    const char letter[4] = {'U', 'D', 'L', 'R'};
    auto inside = [&](int r, int c) { return r >= 0 && r < n && c >= 0 && c < m && grid[r][c] != '#'; };

    // 1) Earliest time any monster can stand on each cell (multi-source BFS).
    vector<vector<int>> monsterTime(n, vector<int>(m, INF));
    queue<pair<int, int>> q;
    int startR = 0, startC = 0;
    for (int r = 0; r < n; r++)
        for (int c = 0; c < m; c++) {
            if (grid[r][c] == 'M') { monsterTime[r][c] = 0; q.push({r, c}); }
            if (grid[r][c] == 'A') { startR = r; startC = c; }
        }
    while (!q.empty()) {
        auto [r, c] = q.front(); q.pop();
        for (int d = 0; d < 4; d++) {
            int nr = r + dr[d], nc = c + dc[d];
            if (inside(nr, nc) && monsterTime[nr][nc] == INF) {
                monsterTime[nr][nc] = monsterTime[r][c] + 1;
                q.push({nr, nc});
            }
        }
    }

    // 2) BFS for us; a cell is safe only if we arrive strictly earlier than any monster.
    vector<vector<int>> myTime(n, vector<int>(m, -1));
    vector<vector<int>> moveUsed(n, vector<int>(m, -1));
    myTime[startR][startC] = 0;
    q.push({startR, startC});
    int exitR = -1, exitC = -1;
    while (!q.empty()) {
        auto [r, c] = q.front(); q.pop();
        if (r == 0 || r == n - 1 || c == 0 || c == m - 1) { exitR = r; exitC = c; break; }
        for (int d = 0; d < 4; d++) {
            int nr = r + dr[d], nc = c + dc[d];
            if (inside(nr, nc) && myTime[nr][nc] == -1 && myTime[r][c] + 1 < monsterTime[nr][nc]) {
                myTime[nr][nc] = myTime[r][c] + 1;
                moveUsed[nr][nc] = d;
                q.push({nr, nc});
            }
        }
    }
    if (exitR < 0) { cout << "NO\n"; return 0; }

    // 3) Rebuild the route by undoing moves from the exit cell.
    string route;
    for (int r = exitR, c = exitC; r != startR || c != startC;) {
        int d = moveUsed[r][c];
        route += letter[d];
        r -= dr[d];
        c -= dc[d];
    }
    reverse(route.begin(), route.end());
    cout << "YES\n" << route.size() << "\n" << route << "\n";
}
