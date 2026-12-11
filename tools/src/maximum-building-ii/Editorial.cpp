#include <bits/stdc++.h>
using namespace std;

// f(w) = #{(lw, rw) : 1<=lw<=A, 1<=rw<=B, lw+rw-1=w}
long long trapF(long long A, long long B, long long w) {
    if (w < 1) return 0;
    long long lo = max(1LL, w + 1 - B);
    long long hi = min(A, w);
    return max(0LL, hi - lo + 1);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    vector<string> grid(n);
    for (int i = 0; i < n; ++i) cin >> grid[i];

    // diff2[a][b] is the second difference over b of
    // (ans[a][b] - ans[a-1][b]). For each row used as the bottom of
    // a histogram and each column j taken as the designated
    // (leftmost) minimum bar, the interval-width counts containing j
    // form a trapezoid f (left choices A, right choices B), added to
    // ans[H][w] for all H = 1..height[j] via O(1) breakpoint updates.
    vector<vector<long long>> diff2(n + 2, vector<long long>(m + 3, 0));
    auto addTrap = [&](int A, int B, int hj) {
        int cand[] = {1, 2, min(A, B) + 1, max(A, B) + 1, A + B - 1, A + B, A + B + 1};
        sort(begin(cand), end(cand));
        int prevW = -1;
        for (int w : cand) {
            if (w == prevW) continue;
            prevW = w;
            if (w < 1 || w > m) continue;
            long long fb = trapF(A, B, w) - 2 * trapF(A, B, w - 1) + trapF(A, B, w - 2);
            if (fb != 0) {
                diff2[1][w] += fb;
                if (hj + 1 <= n) diff2[hj + 1][w] -= fb;
            }
        }
    };

    vector<int> heights(m, 0), prevLess(m), nextLessEq(m), stack(m);
    for (int r = 0; r < n; ++r) {
        for (int j = 0; j < m; ++j) {
            heights[j] = (grid[r][j] == '*') ? 0 : heights[j] + 1;
        }
        int sp = 0;
        for (int j = 0; j < m; ++j) {
            while (sp > 0 && heights[stack[sp - 1]] >= heights[j]) --sp;
            prevLess[j] = (sp == 0) ? -1 : stack[sp - 1];
            stack[sp++] = j;
        }
        sp = 0;
        for (int j = m - 1; j >= 0; --j) {
            while (sp > 0 && heights[stack[sp - 1]] > heights[j]) --sp;
            nextLessEq[j] = (sp == 0) ? m : stack[sp - 1];
            stack[sp++] = j;
        }
        for (int j = 0; j < m; ++j) {
            int hj = heights[j];
            if (hj == 0) continue;
            int A = j - prevLess[j];
            int B = nextLessEq[j] - j;
            addTrap(A, B, hj);
        }
    }

    vector<vector<long long>> ans(n + 1, vector<long long>(m + 1, 0));
    for (int a = 1; a <= n; ++a) {
        long long slope = 0, val = 0;
        for (int b = 1; b <= m; ++b) {
            slope += diff2[a][b];
            val += slope;
            ans[a][b] = ans[a - 1][b] + val;
        }
    }

    for (int a = 1; a <= n; ++a) {
        for (int b = 1; b <= m; ++b) {
            cout << ans[a][b] << (b == m ? '\n' : ' ');
        }
    }
    return 0;
}
