#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    vector<int> frequency(1000001, 0);
    int maxX = 0;
    for (int i = 0; i < n; ++i) {
        int x;
        cin >> x;
        ++frequency[x];
        maxX = max(maxX, x);
    }

    // Scan candidate values from large to small. d can be the gcd of a
    // pair exactly when at least two array values are multiples of d,
    // so the first such d (scanning downwards) is the optimum.
    for (int d = maxX; d >= 1; --d) {
        int multiples = 0;
        for (int m = d; m <= maxX; m += d) {
            multiples += frequency[m];
            if (multiples >= 2) break;  // early exit: we only need two
        }
        if (multiples >= 2) {
            cout << d << '\n';
            return 0;
        }
    }
    return 0;
}
