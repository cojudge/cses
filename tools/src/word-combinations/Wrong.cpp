#include <bits/stdc++.h>
using namespace std;
// accumulates in unsigned 64-bit and reduces only at the very end (overflows)
int main() {
    string s; int k; cin >> s >> k; int n = s.size();
    vector<array<int, 26>> ch(1); ch[0].fill(0); vector<char> w(1, 0);
    for (int i = 0; i < k; i++) { string t; cin >> t; if ((int)t.size() > n) continue; int v = 0;
        for (char c : t) { if (!ch[v][c - 'a']) { ch[v][c - 'a'] = ch.size(); ch.emplace_back(); ch.back().fill(0); w.push_back(0); } v = ch[v][c - 'a']; } w[v] = 1; }
    vector<unsigned long long> d(n + 1); d[0] = 1;
    for (int i = 0; i < n; i++) { if (!d[i]) continue; int v = 0; for (int j = i; j < n; j++) { v = ch[v][s[j] - 'a']; if (!v) break; if (w[v]) d[j + 1] += d[i]; } }
    cout << d[n] % 1000000007ULL << '\n';
}
