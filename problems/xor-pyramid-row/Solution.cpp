#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, k;
    cin >> n >> k;
    vector<int> row(n);
    for (auto& x : row) cin >> x;

    // Climbing 2^b rows: new[t] = old[t] ^ old[t + 2^b]  (C(2^b, i) is odd only for i = 0, 2^b).
    int remaining = n - k;
    for (int jump = 1 << 17; jump >= 1; jump >>= 1) {
        if (!(remaining & jump)) continue;
        int newLength = (int)row.size() - jump;
        for (int t = 0; t < newLength; t++) row[t] ^= row[t + jump];
        row.resize(newLength);
    }

    string out;
    for (int i = 0; i < k; i++) {
        if (i) out += ' ';
        out += to_string(row[i]);
    }
    out += '\n';
    cout << out;
}
