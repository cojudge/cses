#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<int> a(n), b(m);
    for (int& v : a) cin >> v;
    for (int& v : b) cin >> v;

    // len[i][j] = LCS length of suffixes a[i..] and b[j..]
    vector<vector<int>> len(n + 1, vector<int>(m + 1, 0));
    for (int i = n - 1; i >= 0; i--) {
        for (int j = m - 1; j >= 0; j--) {
            if (a[i] == b[j]) len[i][j] = 1 + len[i + 1][j + 1];
            else len[i][j] = max(len[i + 1][j], len[i][j + 1]);
        }
    }

    cout << len[0][0] << '\n';
    int i = 0, j = 0;
    vector<int> subsequence;
    while (i < n && j < m) {
        if (a[i] == b[j]) {
            subsequence.push_back(a[i]);
            i++, j++;
        } else if (len[i + 1][j] >= len[i][j + 1]) {
            i++;
        } else {
            j++;
        }
    }
    for (size_t k = 0; k < subsequence.size(); k++) {
        cout << subsequence[k] << (k + 1 < subsequence.size() ? ' ' : '\n');
    }
    if (subsequence.empty()) cout << '\n';
}
