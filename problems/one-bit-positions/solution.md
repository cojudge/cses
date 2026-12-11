## Approach

For a distance `k`, the answer is the autocorrelation sum `sum_i a[i] * a[i + k]` of the binary array. All of these sums appear in one convolution: convolving the reversed string with the string itself gives, at index `n - 1 + k`, exactly the pairs of ones at distance `k`. The convolution is computed with an NTT under the prime `998244353` (primitive root 3); since every count is at most `n ≤ 2·10^5`, far below the modulus, the modular results are the exact counts. This replaces the quadratic enumeration of all pairs of one positions.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

const int MOD = 998244353;
const int PRIMITIVE_ROOT = 3;

int modPow(long long a, long long e) {
    long long r = 1;
    while (e > 0) {
        if (e & 1) r = r * a % MOD;
        a = a * a % MOD;
        e >>= 1;
    }
    return (int)r;
}

void ntt(vector<int>& a, bool invert) {
    int n = (int)a.size();
    for (int i = 1, j = 0; i < n; i++) {
        int bit = n >> 1;
        for (; j & bit; bit >>= 1) j ^= bit;
        j ^= bit;
        if (i < j) swap(a[i], a[j]);
    }
    for (int len = 2; len <= n; len <<= 1) {
        int wlen = modPow(PRIMITIVE_ROOT, (MOD - 1) / len);
        if (invert) wlen = modPow(wlen, MOD - 2);
        for (int i = 0; i < n; i += len) {
            long long w = 1;
            for (int j = 0; j < len / 2; j++) {
                int u = a[i + j];
                int v = (int)(a[i + j + len / 2] * w % MOD);
                int x = u + v;
                if (x >= MOD) x -= MOD;
                a[i + j] = x;
                int y = u - v;
                if (y < 0) y += MOD;
                a[i + j + len / 2] = y;
                w = w * wlen % MOD;
            }
        }
    }
    if (invert) {
        long long nInv = modPow(n, MOD - 2);
        for (int& v : a) v = (int)(v * nInv % MOD);
    }
}

vector<int> convolution(const vector<int>& a, const vector<int>& b) {
    if (a.empty() || b.empty()) return {};
    int need = (int)a.size() + (int)b.size() - 1;
    int n = 1;
    while (n < need) n <<= 1;
    vector<int> fa(a.begin(), a.end()), fb(b.begin(), b.end());
    fa.resize(n);
    fb.resize(n);
    ntt(fa, false);
    ntt(fb, false);
    for (int i = 0; i < n; i++) fa[i] = (int)((long long)fa[i] * fb[i] % MOD);
    ntt(fa, true);
    fa.resize(need);
    return fa;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string s;
    if (!(cin >> s)) return 0;
    int n = (int)s.size();
    vector<int> a(n), revA(n);
    for (int i = 0; i < n; i++) {
        a[i] = s[i] - '0';
        revA[i] = s[n - 1 - i] - '0';
    }

    // conv[n - 1 + k] = sum_i a[i] * a[i + k], the number of pairs of
    // ones at distance k, for k = 0 .. n - 1.
    vector<int> conv = convolution(revA, a);
    for (int k = 1; k <= n - 1; k++) {
        if (k > 1) cout << ' ';
        cout << conv[n - 1 + k];
    }
    cout << '\n';
}
```
