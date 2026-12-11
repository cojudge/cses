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
    vector<int> heights(n, 0), stack(n, 0);
    vector<long long> ends_at(n, 0);

    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            if (i > 0 && grid[i - 1][j] == grid[i][j]) ++heights[j];
            else heights[j] = 1;
        }
        // Maximal blocks of one letter in row i: within a block the
        // heights are a histogram for that letter, and ends_at[c] is
        // the number of monochromatic rectangles whose bottom side
        // lies on row i and whose right side is column c. With p the
        // previous strictly smaller height,
        //   ends_at[c] = heights[c] * (c - p) + ends_at[p].
        for (int l = 0; l < n; ) {
            int r = l;
            while (r + 1 < n && grid[i][r + 1] == grid[i][l]) ++r;
            int top = 0;
            for (int c = l; c <= r; ++c) {
                while (top > 0 && heights[stack[top - 1]] >= heights[c]) --top;
                int p = (top > 0) ? stack[top - 1] : l - 1;
                ends_at[c] = heights[c] * 1LL * (c - p) + (p >= l ? ends_at[p] : 0);
                answer[grid[i][c] - 'A'] += ends_at[c];
                stack[top++] = c;
            }
            l = r + 1;
        }
    }

    for (int i = 0; i < k; ++i) cout << answer[i] << '\n';
    return 0;
}
