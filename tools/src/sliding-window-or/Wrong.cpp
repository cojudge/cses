#include <bits/stdc++.h>
using namespace std;
// "undoes" the leaving element with xor, which is wrong for or
int main() {
    long long n, k, x, a, b, c; cin >> n >> k >> x >> a >> b >> c;
    vector<long long> v(n); for (int i = 0; i < n; i++) { v[i] = x; x = (a * x + b) % c; }
    long long w = 0, ans = 0;
    for (int i = 0; i < n; i++) { w |= v[i]; if (i >= k) w ^= (w & v[i - k]); if (i >= k - 1) ans ^= w; }
    cout << ans << '\n';
}
