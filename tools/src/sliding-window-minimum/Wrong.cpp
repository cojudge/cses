#include <bits/stdc++.h>
using namespace std;
// reduces x[1] modulo c, which the generator does not do
int main() {
    long long n, k, x, a, b, c; cin >> n >> k >> x >> a >> b >> c;
    x %= c;
    vector<long long> v(n); deque<int> d; long long ans = 0;
    for (int i = 0; i < n; i++) { v[i] = x; x = (a * x + b) % c;
        while (!d.empty() && v[d.back()] >= v[i]) d.pop_back(); d.push_back(i);
        if (d.front() <= i - k) d.pop_front(); if (i >= k - 1) ans ^= v[d.front()]; }
    cout << ans << '\n';
}
