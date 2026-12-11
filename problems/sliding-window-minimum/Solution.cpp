#include <bits/stdc++.h>
using namespace std;

int main() {
    long long n, k, x, a, b, c;
    cin >> n >> k >> x >> a >> b >> c;
    // Deque of indices whose values increase from front to back; front = window minimum.
    vector<long long> value(n);
    deque<int> candidates;
    long long answer = 0;
    for (int i = 0; i < n; i++) {
        value[i] = x;
        x = (a * x + b) % c;
        while (!candidates.empty() && value[candidates.back()] >= value[i]) candidates.pop_back();
        candidates.push_back(i);
        if (candidates.front() <= i - k) candidates.pop_front();  // left the window
        if (i >= k - 1) answer ^= value[candidates.front()];
    }
    cout << answer << '\n';
}
