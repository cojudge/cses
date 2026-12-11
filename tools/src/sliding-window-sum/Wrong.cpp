#include <bits/stdc++.h>
using namespace std;
// 32-bit window sum
int main() {
    long long n, k, x, a, b, c; cin >> n >> k >> x >> a >> b >> c;
    vector<int> v(n); for (int i = 0; i < n; i++) { v[i] = x; x = (a * x + b) % c; }
    int s = 0; long long ans = 0;
    for (int i = 0; i < n; i++) { s += v[i]; if (i >= k) s -= v[i - k]; if (i >= k - 1) ans ^= (unsigned)s; }
    cout << ans << '\n';
}
