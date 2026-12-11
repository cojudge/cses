#include <bits/stdc++.h>
using namespace std;
// inversion count kept in a 32-bit int
int n, k, m; vector<int> t;
void add(int i, int d) { for (; i <= m; i += i & -i) t[i] += d; }
int q(int i) { int s = 0; for (; i > 0; i -= i & -i) s += t[i]; return s; }
int main() {
    scanf("%d %d", &n, &k); vector<int> x(n); for (auto &v : x) scanf("%d", &v);
    vector<int> s = x; sort(s.begin(), s.end()); s.erase(unique(s.begin(), s.end()), s.end()); m = s.size(); t.assign(m + 1, 0);
    int inv = 0, sz = 0;
    for (int i = 0; i < n; i++) {
        int r = lower_bound(s.begin(), s.end(), x[i]) - s.begin() + 1;
        inv += sz - q(r); add(r, 1); sz++;
        if (i >= k) { int o = lower_bound(s.begin(), s.end(), x[i - k]) - s.begin() + 1; add(o, -1); sz--; inv -= q(o - 1); }
        if (i >= k - 1) printf("%d ", inv);
    }
    puts("");
}
