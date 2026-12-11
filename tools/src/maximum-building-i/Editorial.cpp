#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;

    vector<int> heights(m, 0), stack(m + 1, 0);
    long long best = 0;
    string row;
    for (int i = 0; i < n; ++i) {
        cin >> row;
        for (int j = 0; j < m; ++j) {
            heights[j] = (row[j] == '.') ? heights[j] + 1 : 0;
        }
        // Largest rectangle in the histogram of this row, with a
        // zero-height sentinel column at the end.
        int top = 0;
        for (int j = 0; j <= m; ++j) {
            int cur = (j == m) ? 0 : heights[j];
            while (top > 0 && heights[stack[top - 1]] > cur) {
                int height = heights[stack[--top]];
                int left = (top > 0) ? stack[top - 1] : -1;
                long long area = 1LL * height * (j - left - 1);
                best = max(best, area);
            }
            if (j < m) stack[top++] = j;
        }
    }
    cout << best << '\n';
    return 0;
}
