#include <bits/stdc++.h>
using namespace std;

int main() {
    long long n, k, x, a, b, c;
    cin >> n >> k >> x >> a >> b >> c;
    vector<long long> value(n);
    for (long long i = 0; i < n; i++) {
        value[i] = x;
        x = (a * x + b) % c;
    }
    // Xor is its own inverse, so the leaving element is removed by xoring it again.
    long long windowXor = 0, answer = 0;
    for (long long i = 0; i < n; i++) {
        windowXor ^= value[i];
        if (i >= k) windowXor ^= value[i - k];
        if (i >= k - 1) answer ^= windowXor;
    }
    cout << answer << '\n';
}
