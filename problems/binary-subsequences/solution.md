## Approach

Track the effect of appending bits through gains: appending `c` to a string creates `T - snap_c` new distinct subsequences, where `T` is the current count including the empty subsequence and `snap_c` is `T` before the previous `c`. Writing `g_c = T - snap_c` for the gain of appending `c` again, the pair evolves as `(g0, g1) -> (g0, g0 + g1)` for a `0` and `(g0 + g1, g1)` for a `1`, starting from `(1, 1)`, and the invariant `T = g0 + g1 - 1` holds throughout. Reaching exactly `n` distinct subsequences therefore means reaching a coprime pair `(a, n + 2 - a)` from `(1, 1)` by those moves, using subtractive-Euclidean steps as the length. The optimum is the minimum step count over all coprime `a`; strong candidates are floors of `(n + 2) * p / q` for small coprime `p, q` and neighbours of powers of two. Reversing the subtractive Euclid path of the best pair gives the appended characters in forward order.

## Complexity Analysis

- **Time Complexity:** O(log n) candidate evaluations, each O(log n)
- **Space Complexity:** O(log n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

long long gcdLL(long long a, long long b) {
    return std::gcd(a, b);
}

// Number of subtractive Euclidean steps from (a, b) to (1, 1), computed
// with divisions (quotients summed).
long long subtractiveSteps(long long a, long long b) {
    long long steps = 0;
    while (!(a == 1 && b == 1)) {
        if (a > b) {
            long long q = a / b, r = a % b;
            if (r == 0) {
                steps += q - 1;
                a = b;
            } else {
                steps += q;
                a = r;
            }
        } else {
            long long q = b / a, r = b % a;
            if (r == 0) {
                steps += q - 1;
                b = a;
            } else {
                steps += q;
                b = r;
            }
        }
    }
    return steps;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    long long n;
    if (!(cin >> n)) return 0;
    long long S = n + 2;

    // Appending a bit to a string: if T is the number of distinct
    // subsequences including the empty one and g_c is the gain from
    // appending c again, then (g0, g1) evolves as (g0, g0+g1) for a 0
    // and (g0+g1, g1) for a 1, while T increases by the appended gain.
    // The invariant T = g0 + g1 - 1 holds throughout (starting from
    // (1, 1, 1)), so reaching T = n + 1 means reaching a coprime pair
    // (a, S - a) from (1, 1) by those moves. The number of appends is
    // the subtractive-Euclidean step count of the pair, minimized over
    // a coprime to S. Good candidates a are floors of S * p/q for small
    // coprime p, q (best rational approximations) and neighbours of
    // powers of two.
    set<long long> cand;
    cand.insert(1);
    cand.insert(S - 1);
    for (long long p = 1; p < 40; p++) {
        for (long long qq = 1; qq < 40; qq++) {
            if (gcdLL(p, qq) != 1) continue;
            for (auto frac : {pair<long long, long long>{p, qq}, pair<long long, long long>{qq, p}}) {
                long long a = (S * frac.first) / frac.second;
                for (long long v : {a - 1, a, a + 1}) {
                    if (1 <= v && v < S) cand.insert(v);
                }
            }
        }
    }
    for (long long pw = 1; pw < S; pw *= 2) {
        for (long long v : {pw - 1, pw, pw + 1, S - pw - 1, S - pw, S - pw + 1}) {
            if (1 <= v && v < S) cand.insert(v);
        }
    }

    long long bestA = 1, bestSteps = LLONG_MAX;
    for (long long a : cand) {
        if (gcdLL(a, S) != 1) continue;
        long long steps = subtractiveSteps(a, S - a);
        if (steps < bestSteps) {
            bestSteps = steps;
            bestA = a;
        }
    }

    // Reverse the subtractive Euclid path from (bestA, S - bestA) to
    // (1, 1); each subtraction corresponds to one appended character.
    string rev;
    long long x = bestA, y = S - bestA;
    while (!(x == 1 && y == 1)) {
        if (x > y) {
            rev.push_back('1');
            x -= y;
        } else {
            rev.push_back('0');
            y -= x;
        }
    }
    string ans(rev.rbegin(), rev.rend());
    cout << ans << '\n';
}
```
