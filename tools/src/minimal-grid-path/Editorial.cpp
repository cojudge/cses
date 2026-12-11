#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<string> grid(n);
    for (auto& row : grid) cin >> row;

    string answer(1, grid[0][0]);
    vector<int> frontier = {0};          // row indices of the current diagonal's good squares
    vector<char> queued(n, 0);           // dedupe for the next frontier
    for (int diag = 1; diag <= 2 * n - 2; diag++) {
        // candidate squares on this diagonal: one step right or down from the frontier
        vector<int> candidates;
        char smallest = 'Z' + 1;
        for (int r : frontier) {
            int c = diag - 1 - r;
            for (int step = 0; step < 2; step++) {
                int nr = r + step, nc = c + 1 - step;  // step 0: right, step 1: down
                if (nr >= n || nc >= n) continue;
                smallest = min(smallest, grid[nr][nc]);
                candidates.push_back(nr);
            }
        }
        vector<int> next;
        for (int r : candidates) {
            int c = diag - r;
            if (grid[r][c] == smallest && !queued[r]) {
                queued[r] = 1;
                next.push_back(r);
            }
        }
        for (int r : next) queued[r] = 0;
        answer.push_back(smallest);
        frontier = move(next);
    }
    cout << answer << '\n';
}
