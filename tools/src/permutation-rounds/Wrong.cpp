#include <bits/stdc++.h>
using namespace std;
// computes the lcm in 64 bits (overflows) and only reduces at the end
int main() {
    int n; scanf("%d", &n); vector<int> p(n + 1); for (int i = 1; i <= n; i++) scanf("%d", &p[i]);
    vector<char> s(n + 1); unsigned long long l = 1;
    for (int i = 1; i <= n; i++) if (!s[i]) { int c = 0; for (int v = i; !s[v]; v = p[v]) { s[v] = 1; c++; } l = l / __gcd(l, (unsigned long long)c) * c; }
    printf("%llu\n", l % 1000000007ULL);
}
