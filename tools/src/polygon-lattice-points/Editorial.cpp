#include <bits/stdc++.h>
using namespace std;

using i128 = __int128_t;

string toString(i128 v) {
    if (v == 0) return "0";
    bool neg = v < 0;
    if (neg) v = -v;
    string s;
    while (v > 0) {
        s.push_back(char('0' + (int)(v % 10)));
        v /= 10;
    }
    if (neg) s.push_back('-');
    reverse(s.begin(), s.end());
    return s;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    vector<long long> xs(n), ys(n);
    for (int i = 0; i < n; i++) cin >> xs[i] >> ys[i];

    i128 doubled = 0;        // |shoelace sum| = 2 * area (needs > 64 bits)
    long long boundary = 0;  // B in Pick's theorem
    for (int i = 0; i < n; i++) {
        int j = (i + 1) % n;
        doubled += i128(xs[i]) * ys[j] - i128(xs[j]) * ys[i];
        long long steps = std::gcd(
            (long long) llabs(xs[j] - xs[i]),
            (long long) llabs(ys[j] - ys[i]));
        boundary += steps;  // lattice points on this edge, counted half-open
    }
    if (doubled < 0) doubled = -doubled;

    // Pick's theorem: area = I + B / 2 - 1, so I = (2 * area - B) / 2 + 1.
    i128 interior = (doubled - boundary) / 2 + 1;
    cout << toString(interior) << ' ' << boundary << '\n';
}
