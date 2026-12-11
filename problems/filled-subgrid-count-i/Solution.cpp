#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, k;
    if (!(cin >> n >> k)) return 0;
    vector<string> grid(n);
    for (int i = 0; i < n; ++i) cin >> grid[i];

    vector<long long> answer(k, 0);
    vector<int> prev(n, 0), cur(n, 0);
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            int c = grid[i][j] - 'A';
            int v = 1;
            if (i > 0 && j > 0 && grid[i - 1][j] == grid[i][j]
                && grid[i][j - 1] == grid[i][j]
                && grid[i - 1][j - 1] == grid[i][j]) {
                v = 1 + min({prev[j], cur[j - 1], prev[j - 1]});
            }
            cur[j] = v;
            answer[c] += v;
        }
        prev.swap(cur);
    }

    for (int i = 0; i < k; ++i) cout << answer[i] << '\n';
    return 0;
}
