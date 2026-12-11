#include <bits/stdc++.h>
using namespace std;
// only allows NON-overlapping occurrences: binary search on length with a "start positions far enough apart" check
int main() { string s; cin >> s; int n = s.size(); int lo = 0, hi = n / 2; string best = "-1";
    while (lo < hi) { int L = (lo + hi + 1) / 2; unordered_map<string, int> first; bool ok = false; string w;
        for (int i = 0; i + L <= n && !ok; i++) { string t = s.substr(i, L); auto it = first.find(t); if (it == first.end()) first[t] = i; else if (i - it->second >= L) { ok = true; w = t; } }
        if (ok) { lo = L; best = w; } else hi = L - 1; }
    cout << best << '\n'; }
