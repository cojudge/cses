#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        // Orient every edge from the smaller label to the larger one.
        // Labels strictly increase along any directed path, so the
        // resulting directed graph cannot contain a directed cycle.
        if (a > b) swap(a, b);
        cout << a << ' ' << b << '\n';
    }
}
