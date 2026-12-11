## Approach

Use polynomial rolling hashes with position weights. For a range `[l, r]`, the forward-normalised hash `sum v[i] * B^(i-l)` reads the substring left to right, while `sum v[i] * B^(r-i)` reads it right to left; the range is a palindrome exactly when the two agree. Two Fenwick trees per modulus store `v[i] * B^i` and `v[i] * B^(-i)`, so both quantities are range sums (rescaled by powers of `B` or its modular inverse), point changes are delta updates, and using two independent mod primes makes hash collisions negligible.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

struct Fenwick {
    int n;
    long long mod;
    vector<long long> bit;
    Fenwick(int n, long long mod) : n(n), mod(mod), bit(n + 1, 0) {}
    void add(int idx, long long delta) {  // 0-based position, delta in [0, mod)
        for (int i = idx + 1; i <= n; i += i & -i) {
            bit[i] += delta;
            if (bit[i] >= mod) bit[i] -= mod;
        }
    }
    long long sumPrefix(int idx) const {  // positions 0..idx (idx may be -1)
        long long s = 0;
        for (int i = idx + 1; i > 0; i -= i & -i) {
            s += bit[i];
            if (s >= mod) s -= mod;
        }
        return s;
    }
    long long rangeSum(int l, int r) const {
        long long s = sumPrefix(r) - sumPrefix(l - 1);
        return s < 0 ? s + mod : s;
    }
};

long long modPow(long long a, long long e, long long mod) {
    long long r = 1;
    while (e > 0) {
        if (e & 1) r = r * a % mod;
        a = a * a % mod;
        e >>= 1;
    }
    return r;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    const long long MOD1 = 1000000007LL, MOD2 = 1000000009LL;
    const long long BASE = 9113823LL;  // any value coprime to both moduli

    int n, ops;
    if (!(cin >> n >> ops)) return 0;
    string s;
    cin >> s;

    // For each modulus keep two Fenwick trees over the position-weighted
    // values v[i] * BASE^i and v[i] * BASE^{-i}. A range [l, r] is a
    // palindrome exactly when its forward-normalised hash
    //   sum v[i] * BASE^{i-l}
    // equals its reverse-normalised hash
    //   sum v[i] * BASE^{r-i},
    // and both are range sums of the weighted trees, rescaled.
    struct HashTrees {
        long long mod;
        vector<long long> powBase, invPowBase;
        Fenwick fwd, rev;
        HashTrees(int n, long long mod, long long base) : mod(mod), fwd(n, mod), rev(n, mod) {
            powBase.assign(n + 1, 1);
            for (int i = 1; i <= n; i++) powBase[i] = powBase[i - 1] * base % mod;
            long long invBase = modPow(base, mod - 2, mod);
            invPowBase.assign(n + 1, 1);
            for (int i = 1; i <= n; i++) invPowBase[i] = invPowBase[i - 1] * invBase % mod;
        }
        void addPoint(int idx, long long delta) {
            long long d = ((delta % mod) + mod) % mod;
            fwd.add(idx, d * powBase[idx] % mod);
            rev.add(idx, d * invPowBase[idx] % mod);
        }
        bool isPalindrome(int l, int r) const {
            long long forward = fwd.rangeSum(l, r) * invPowBase[l] % mod;
            long long reverse = rev.rangeSum(l, r) * powBase[r] % mod;
            return forward == reverse;
        }
    };

    HashTrees h1(n, MOD1, BASE), h2(n, MOD2, BASE);
    for (int i = 0; i < n; i++) {
        long long v = s[i] - 'a' + 1;
        h1.addPoint(i, v);
        h2.addPoint(i, v);
    }

    string out;
    out.reserve(ops * 4);
    while (ops--) {
        int type;
        cin >> type;
        if (type == 1) {
            int k;
            string xs;
            cin >> k >> xs;
            int idx = k - 1;
            long long delta = (xs[0] - 'a' + 1) - (s[idx] - 'a' + 1);
            s[idx] = xs[0];
            if (delta != 0) {
                h1.addPoint(idx, delta);
                h2.addPoint(idx, delta);
            }
        } else {
            int a, b;
            cin >> a >> b;
            bool ok = h1.isPalindrome(a - 1, b - 1) && h2.isPalindrome(a - 1, b - 1);
            out += ok ? "YES\n" : "NO\n";
        }
    }
    cout << out;
}
```
