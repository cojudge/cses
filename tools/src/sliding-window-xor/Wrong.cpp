#include <bits/stdc++.h>
using namespace std;
// generator computed with 32-bit products (overflows)
int main() {
    long long n, k; int x, a, b, c; cin >> n >> k >> x >> a >> b >> c;
    vector<int> v(n); for (int i = 0; i < n; i++) { v[i] = x; x = (int)((unsigned)a * (unsigned)x + b) % c; if (x < 0) x += c; }
    long long w = 0, ans = 0;
    for (int i = 0; i < n; i++) { w ^= v[i]; if (i >= k) w ^= v[i - k]; if (i >= k - 1) ans ^= w; }
    cout << ans << '\n';
}
