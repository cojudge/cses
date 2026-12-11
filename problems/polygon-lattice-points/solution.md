## Approach

Apply Pick's theorem, `area = I + B / 2 - 1`, where `I` is the number of interior lattice points and `B` the number on the boundary, and rearrange to `I = (2 * area - B) / 2 + 1`. The doubled area comes from the shoelace formula. On an edge from `(x1, y1)` to `(x2, y2)`, exactly `gcd(|dx|, |dy|)` lattice steps lie along the edge, each contributing one new boundary point in a half-open count, so summing the gcds over all edges gives `B`. The doubled area can reach about 10^23, so 128-bit (or arbitrary-precision) integers are used.

## Complexity Analysis

- **Time Complexity:** O(n log C) for the gcd computations, C ≤ 2·10^9
- **Space Complexity:** O(n)

## Implementation

```cpp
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
```
