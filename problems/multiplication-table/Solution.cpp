#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    long long n;
    if (!(cin >> n)) return 0;
    long long target = (n * n + 1) / 2;

    // Binary search the middle entry value x: the count of entries
    // i*j <= x is sum_i min(n, x / i), monotone in x, and the answer
    // is the smallest x whose count reaches the target rank.
    long long lo = 1, hi = n * n;
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;
        long long count = 0;
        for (long long i = 1; i <= n; ++i) {
            count += min(n, mid / i);
            if (count >= target) break;
        }
        if (count >= target) hi = mid;
        else lo = mid + 1;
    }
    cout << lo << '\n';
    return 0;
}
