## Approach

The sliding-mask sums are the convolution of the signal with the *reversed* mask: at each alignment the overlapping products are exactly the terms of one convolution coefficient. A coefficient sums up to 2·10^5 products of values up to 100, reaching 2·10^9, which exceeds a single NTT prime near 10^9, so the convolution is computed under two NTT primes (`998244353` and `1004535809`, both with primitive root 3) and the residues are recombined with CRT; the combined modulus of about 10^18 makes the recovered integers exact.

## Complexity Analysis

- **Time Complexity:** O((n + m) log (n + m))
- **Space Complexity:** O(n + m)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int modPow(long long a, long long e, int mod) {
    long long r = 1;
    while (e > 0) {
        if (e & 1) r = r * a % mod;
        a = a * a % mod;
        e >>= 1;
    }
    return (int)r;
}

void ntt(vector<int>& a, bool invert, int mod, int root) {
    int n = (int)a.size();
    for (int i = 1, j = 0; i < n; i++) {
        int bit = n >> 1;
        for (; j & bit; bit >>= 1) j ^= bit;
        j ^= bit;
        if (i < j) swap(a[i], a[j]);
    }
    for (int len = 2; len <= n; len <<= 1) {
        int wlen = modPow(root, (mod - 1) / len, mod);
        if (invert) wlen = modPow(wlen, mod - 2, mod);
        for (int i = 0; i < n; i += len) {
            long long w = 1;
            for (int j = 0; j < len / 2; j++) {
                int u = a[i + j];
                int v = (int)(a[i + j + len / 2] * w % mod);
                int x = u + v;
                if (x >= mod) x -= mod;
                a[i + j] = x;
                int y = u - v;
                if (y < 0) y += mod;
                a[i + j + len / 2] = y;
                w = w * wlen % mod;
            }
        }
    }
    if (invert) {
        long long nInv = modPow(n, mod - 2, mod);
        for (int& v : a) v = (int)(v * nInv % mod);
    }
}

vector<int> convolutionMod(const vector<int>& a, const vector<int>& b, int mod, int root) {
    int need = (int)a.size() + (int)b.size() - 1;
    int n = 1;
    while (n < need) n <<= 1;
    vector<int> fa(a.begin(), a.end()), fb(b.begin(), b.end());
    fa.resize(n);
    fb.resize(n);
    ntt(fa, false, mod, root);
    ntt(fb, false, mod, root);
    for (int i = 0; i < n; i++) fa[i] = (int)((long long)fa[i] * fb[i] % mod);
    ntt(fa, true, mod, root);
    fa.resize(need);
    return fa;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    vector<int> a(n), b(m);
    for (int& v : a) cin >> v;
    for (int& v : b) cin >> v;
    vector<int> revB(b.rbegin(), b.rend());

    // Sliding-mask sums are the convolution of a with the reversed mask.
    // A coefficient is a sum of at most 2*10^5 products of numbers up to
    // 100, reaching 2*10^9: beyond a single NTT prime near 10^9. Two
    // primes plus CRT (combined modulus about 10^18) recover the exact
    // integer values.
    const int MOD1 = 998244353;
    const int MOD2 = 1004535809;
    vector<int> c1 = convolutionMod(a, revB, MOD1, 3);
    vector<int> c2 = convolutionMod(a, revB, MOD2, 3);
    long long invP1 = modPow(MOD1, MOD2 - 2, MOD2);

    int outSize = n + m - 1;
    for (int i = 0; i < outSize; i++) {
        if (i > 0) cout << ' ';
        long long r1 = c1[i], r2 = c2[i];
        long long t = (r2 - r1) % MOD2;
        if (t < 0) t += MOD2;
        t = t * invP1 % MOD2;
        long long value = r1 + (long long)MOD1 * t;
        cout << value;
    }
    cout << '\n';
}
```
