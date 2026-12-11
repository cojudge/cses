## Approach

Count frequencies of each apple weight and of each banana weight. The number of pairs with combined weight `w` is the coefficient of `x^w` in the product of the two frequency polynomials, so all answers are one convolution of the two frequency arrays (indexed by weight). Pair counts can reach `n * m`, about 4·10^10, beyond a single NTT prime near 10^9, so the convolution is computed under two NTT primes (`998244353` and `1004535809`) and recombined with CRT; the combined modulus of about 10^18 makes every count exact.

## Complexity Analysis

- **Time Complexity:** O(k log k)
- **Space Complexity:** O(k)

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

void ntt(vector<int>& a, bool invert, int mod) {
    int n = (int)a.size();
    for (int i = 1, j = 0; i < n; i++) {
        int bit = n >> 1;
        for (; j & bit; bit >>= 1) j ^= bit;
        j ^= bit;
        if (i < j) swap(a[i], a[j]);
    }
    for (int len = 2; len <= n; len <<= 1) {
        int wlen = modPow(3, (mod - 1) / len, mod);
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

vector<int> convolutionMod(const vector<int>& a, const vector<int>& b, int mod) {
    int need = (int)a.size() + (int)b.size() - 1;
    int n = 1;
    while (n < need) n <<= 1;
    vector<int> fa(a.begin(), a.end()), fb(b.begin(), b.end());
    fa.resize(n);
    fb.resize(n);
    ntt(fa, false, mod);
    ntt(fb, false, mod);
    for (int i = 0; i < n; i++) fa[i] = (int)((long long)fa[i] * fb[i] % mod);
    ntt(fa, true, mod);
    fa.resize(need);
    return fa;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int k, n, m;
    if (!(cin >> k >> n >> m)) return 0;
    vector<int> freqA(k + 1, 0), freqB(k + 1, 0);
    for (int i = 0; i < n; i++) {
        int v;
        cin >> v;
        freqA[v]++;
    }
    for (int i = 0; i < m; i++) {
        int v;
        cin >> v;
        freqB[v]++;
    }

    // The answer for combined weight w is the convolution coefficient of
    // the two frequency arrays at index w. Counts reach n * m, about
    // 4 * 10^10, beyond one NTT prime near 10^9, so two primes are
    // combined with CRT (combined modulus about 10^18).
    const int MOD1 = 998244353;
    const int MOD2 = 1004535809;
    vector<int> c1 = convolutionMod(freqA, freqB, MOD1);
    vector<int> c2 = convolutionMod(freqA, freqB, MOD2);
    long long invP1 = modPow(MOD1, MOD2 - 2, MOD2);

    for (int w = 2; w <= 2 * k; w++) {
        if (w > 2) cout << ' ';
        long long r1 = c1[w], r2 = c2[w];
        long long t = (r2 - r1) % MOD2;
        if (t < 0) t += MOD2;
        t = t * invP1 % MOD2;
        cout << r1 + (long long)MOD1 * t;
    }
    cout << '\n';
}
```
