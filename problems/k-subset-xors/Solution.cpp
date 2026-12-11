#include <bits/stdc++.h>
using namespace std;

const int BITS = 30;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, k;
    cin >> n >> k;
    array<int, BITS> basis{};  // basis[b]: vector with leading bit b, or 0
    int rank = 0;
    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        for (int b = BITS - 1; b >= 0 && x != 0; b--) {
            if (!(x >> b & 1)) continue;
            if (basis[b] == 0) {
                basis[b] = x;
                rank++;
                x = 0;
            } else {
                x ^= basis[b];
            }
        }
    }

    // Reduce: the leading bit of each vector must not appear in any other vector.
    for (int b = 0; b < BITS; b++) {
        if (basis[b] == 0) continue;
        for (int c = b + 1; c < BITS; c++)
            if (basis[c] >> b & 1) basis[c] ^= basis[b];
    }
    vector<int> vectors;  // sorted by leading bit, ascending
    for (int b = 0; b < BITS; b++)
        if (basis[b]) vectors.push_back(basis[b]);

    // Each span value occurs 2^(n - rank) times.
    int shift = min(n - rank, 40);
    string out;
    for (int i = 0; i < k; i++) {
        long long index = shift >= 40 ? 0 : (long long)i >> shift;
        int value = 0;
        for (int t = 0; t < rank; t++)
            if (index >> t & 1) value ^= vectors[t];
        if (i) out += ' ';
        out += to_string(value);
    }
    out += '\n';
    cout << out;
}
