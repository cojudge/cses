#include <bits/stdc++.h>
using namespace std;

const int BITS = 30;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    array<int, BITS> basis{};  // basis[b]: vector with leading bit b, or 0
    int rank = 0;
    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        for (int b = BITS - 1; b >= 0 && x != 0; b--) {
            if (!(x >> b & 1)) continue;
            if (basis[b] == 0) {
                basis[b] = x;  // independent of the previous vectors
                rank++;
                x = 0;
            } else {
                x ^= basis[b];
            }
        }
    }
    cout << (1LL << rank) << '\n';
}
