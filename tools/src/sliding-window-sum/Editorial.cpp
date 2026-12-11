#include <bits/stdc++.h>
using namespace std;

int main() {
    long long n, k, x, a, b, c;
    cin >> n >> k >> x >> a >> b >> c;
    // Store the generated values so the element leaving the window can be subtracted.
    vector<long long> value(n);
    for (long long i = 0; i < n; i++) {
        value[i] = x;
        x = (a * x + b) % c;  // a*x <= 10^18 fits in 64 bits
    }
    long long windowSum = 0, answer = 0;
    for (long long i = 0; i < n; i++) {
        windowSum += value[i];
        if (i >= k) windowSum -= value[i - k];
        if (i >= k - 1) answer ^= windowSum;
    }
    cout << answer << '\n';
}
