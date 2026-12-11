#include <bits/stdc++.h>
using namespace std;
// counts only DISTINCT substrings (solves Substring Order I instead)
int main() { string s; long long k; cin >> s >> k; int n = s.size(); vector<int> sa(n); iota(sa.begin(), sa.end(), 0);
    sort(sa.begin(), sa.end(), [&](int a, int b) { return s.compare(a, string::npos, s, b, string::npos) < 0; });
    for (int i = 0; i < n; i++) { int h = 0; if (i) while (sa[i] + h < n && sa[i - 1] + h < n && s[sa[i] + h] == s[sa[i - 1] + h]) h++;
        long long f = n - sa[i] - h; if (k <= f) { cout << s.substr(sa[i], h + k) << '\n'; return 0; } k -= f; }
    cout << s.substr(sa[n - 1]) << '\n'; }
