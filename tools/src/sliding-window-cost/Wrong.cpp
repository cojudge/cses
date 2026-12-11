#include <bits/stdc++.h>
using namespace std;
// correct method but the cost is accumulated in a 32-bit int
int main() {
    int n, k; scanf("%d %d", &n, &k); vector<long long> x(n); for (auto &v : x) scanf("%lld", &v);
    multiset<long long> lo, hi; long long sl = 0, sh = 0; int want = (k + 1) / 2;
    auto fix = [&]() {
        while ((int)lo.size() > want) { auto it = prev(lo.end()); sl -= *it; sh += *it; hi.insert(*it); lo.erase(it); }
        while ((int)lo.size() < want) { auto it = hi.begin(); sh -= *it; sl += *it; lo.insert(*it); hi.erase(it); }
        while (!hi.empty() && *prev(lo.end()) > *hi.begin()) { long long a = *prev(lo.end()), b = *hi.begin(); lo.erase(prev(lo.end())); hi.erase(hi.begin()); lo.insert(b); hi.insert(a); sl += b - a; sh += a - b; }
    };
    for (int i = 0; i < n; i++) {
        hi.insert(x[i]); sh += x[i];
        if (i >= k) { auto it = lo.find(x[i - k]); if (it != lo.end() && x[i - k] <= *prev(lo.end())) { lo.erase(it); sl -= x[i - k]; } else { hi.erase(hi.find(x[i - k])); sh -= x[i - k]; } }
        if (i >= k - 1) { fix(); long long m = *prev(lo.end()); int c = (int)(m * (long long)lo.size() - sl + sh - m * (long long)hi.size()); printf("%d ", c); }
    }
    puts("");
}
