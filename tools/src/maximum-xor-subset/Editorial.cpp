#include <bits/stdc++.h>
using namespace std;

const int BITS = 30;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    // basis[b] is either 0 or a vector whose highest set bit is b
    array<int, BITS> basis{};
    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        for (int b = BITS - 1; b >= 0 && x != 0; b--) {
            if (!(x >> b & 1)) continue;
            if (basis[b] == 0) {
                basis[b] = x;
                x = 0;
            } else {
                x ^= basis[b];
            }
        }
    }

    // Greedy from the highest bit: take a vector if it increases the value.
    int best = 0;
    for (int b = BITS - 1; b >= 0; b--) best = max(best, best ^ basis[b]);
    cout << best << '\n';
}
