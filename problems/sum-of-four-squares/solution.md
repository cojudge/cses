## Approach

By Lagrange's four-square theorem every `n` is a sum of four squares, i.e. a sum of two sums of two squares. Precompute, for every `s` up to the largest query, one pair `(x, y)` with `x^2 + y^2 = s` when such a pair exists (there are only Theta(max_n) such pairs with `x, y ≥ 0`). For each query, search pairs `(a, b)` in decreasing order until the remainder `n - a^2 - b^2` is in the table; the representation promised by the theorem guarantees that the search finds a pair, and the stored pair for the remainder supplies the last two squares. Any representation is accepted.

## Complexity Analysis

- **Time Complexity:** O(max_n) to build the two-square table (the pairs with `x^2 + y^2 ≤ max_n`), plus the pair search per query, bounded by the stated bound on the sum of the queries
- **Space Complexity:** O(max_n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int isqrt_int(int x) {
    int r = (int)std::sqrt((double)x);
    while ((r + 1) * (r + 1) <= x) ++r;
    while (r * r > x) --r;
    return r;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    if (!(cin >> t)) return 0;
    vector<int> queries(t);
    int max_n = 0;
    for (int i = 0; i < t; ++i) {
        cin >> queries[i];
        max_n = max(max_n, queries[i]);
    }

    // rep[s] packs one pair (x, y) with x*x + y*y = s as (x << 12) | y
    // (x and y are at most 3162 < 4096), or -1 when s is not a sum of
    // two squares.
    vector<int> rep(max_n + 1, -1);
    int lim = isqrt_int(max_n);
    for (int x = 0; x <= lim; ++x) {
        int ymax = isqrt_int(max_n - x * x);
        for (int y = 0; y <= ymax; ++y) {
            int s = x * x + y * y;
            if (rep[s] == -1) rep[s] = (x << 12) | y;
        }
    }

    // Lagrange's theorem gives a representation as four squares; split
    // it as (a, b) plus a sum of two squares and search for such a, b.
    for (int n : queries) {
        bool done = false;
        for (int a = isqrt_int(n); a >= 0 && !done; --a) {
            int rem_a = n - a * a;
            for (int b = isqrt_int(rem_a); b >= 0; --b) {
                int rest = rem_a - b * b;
                int code = rep[rest];
                if (code != -1) {
                    int x = code >> 12;
                    int y = code & 4095;
                    cout << a << ' ' << b << ' ' << x << ' ' << y << '\n';
                    done = true;
                    break;
                }
            }
        }
    }
    return 0;
}
```
