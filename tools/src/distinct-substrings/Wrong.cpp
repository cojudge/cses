#include <bits/stdc++.h>
using namespace std;
// right idea (n(n+1)/2 - sum of LCP) but computed in 32-bit int
int main() { string s; cin >> s; int n = s.size(); vector<int> sa(n); iota(sa.begin(), sa.end(), 0);
    sort(sa.begin(), sa.end(), [&](int a, int b) { return s.compare(a, string::npos, s, b, string::npos) < 0; });
    int total = n * (n + 1) / 2;
    for (int i = 1; i < n; i++) { int h = 0; while (sa[i] + h < n && sa[i - 1] + h < n && s[sa[i] + h] == s[sa[i - 1] + h]) h++; total -= h; }
    cout << total << '\n'; }
