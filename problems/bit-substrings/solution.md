## Approach

Let `h[t]` be one plus the length of the `t`-th zero gap (before the first one, between consecutive ones, and after the last one). Substrings with no ones lie inside a single gap, contributing the triangular numbers of its length. A substring containing ones `i … i+k−1` can start in `h[i−1]` ways and end in `h[i+k−1]` ways, so the count for each `k ≥ 1` is the autocorrelation `Σ_t h[t]·h[t+k]` of the gap sequence; all of these values appear in a single convolution of `h` with its reversal.

## Complexity Analysis

- **Time Complexity:** O(n log n) for the convolution
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

using cd = complex<long double>;
const long double PI = acosl(-1.0L);

void fft(vector<cd>& a, bool invert) {
    int n = (int)a.size();
    for (int i = 1, j = 0; i < n; ++i) {
        int bit = n >> 1;
        for (; j & bit; bit >>= 1) j ^= bit;
        j ^= bit;
        if (i < j) swap(a[i], a[j]);
    }
    for (int len = 2; len <= n; len <<= 1) {
        long double ang = 2 * PI / len * (invert ? -1 : 1);
        cd wlen(cos(ang), sin(ang));
        for (int i = 0; i < n; i += len) {
            cd w(1);
            for (int j = 0; j < len / 2; ++j) {
                cd u = a[i + j];
                cd v = a[i + j + len / 2] * w;
                a[i + j] = u + v;
                a[i + j + len / 2] = u - v;
                w *= wlen;
            }
        }
    }
    if (invert) {
        for (auto& x : a) x /= n;
    }
}

vector<long long> convolution(const vector<int>& a, const vector<int>& b) {
    int need = (int)a.size() + (int)b.size() - 1;
    int n = 1;
    while (n < need) n <<= 1;
    vector<cd> fa(n), fb(n);
    for (size_t i = 0; i < a.size(); ++i) fa[i] = cd(a[i], 0);
    for (size_t i = 0; i < b.size(); ++i) fb[i] = cd(b[i], 0);
    fft(fa, false);
    fft(fb, false);
    for (int i = 0; i < n; ++i) fa[i] *= fb[i];
    fft(fa, true);
    vector<long long> res(need);
    for (int i = 0; i < need; ++i) res[i] = llround((double)fa[i].real());
    return res;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string s;
    if (!(cin >> s)) return 0;
    int n = (int)s.size();

    // h[t] = (length of the t-th zero gap) + 1: before the first one,
    // between consecutive ones, and after the last one. A substring
    // whose first and last ones are ones i..i+k-1 (1-based among the
    // ones) can start in h[i-1] ways and end in h[i+k-1] ways, so
    // the answer for k >= 1 is the autocorrelation sum_t h[t]*h[t+k],
    // read off from one convolution of h with its reversal. The
    // k = 0 answer simply sums the triangular numbers of the gaps.
    vector<int> ones;
    for (int i = 0; i < n; ++i) {
        if (s[i] == '1') ones.push_back(i);
    }
    int m = (int)ones.size();

    vector<int> h;
    int prev = -1;
    for (int pos : ones) {
        h.push_back(pos - prev);
        prev = pos;
    }
    h.push_back(n - prev);
    int L = (int)h.size();

    vector<long long> answer(n + 1, 0);
    for (int gapPlusOne : h) {
        long long gap = gapPlusOne - 1;
        answer[0] += gap * (gap + 1) / 2;
    }

    if (m > 0) {
        vector<int> rev = h;
        reverse(rev.begin(), rev.end());
        vector<long long> conv = convolution(h, rev);
        // conv[L-1+k] = sum_t h[t] * h[t+k]
        for (int k = 1; k <= m; ++k) {
            answer[k] = conv[L - 1 + k];
        }
    }

    for (int i = 0; i <= n; ++i) {
        if (i) cout << ' ';
        cout << answer[i];
    }
    cout << '\n';
    return 0;
}
```
