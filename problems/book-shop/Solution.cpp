#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, budget;
    cin >> n >> budget;
    vector<int> price(n), pages(n);
    for (int& p : price) cin >> p;
    for (int& p : pages) cin >> p;

    vector<int> best(budget + 1, 0);  // best[b] = max pages with total price <= b
    for (int i = 0; i < n; i++) {
        for (int b = budget; b >= price[i]; b--) {  // downwards: each book used once
            best[b] = max(best[b], best[b - price[i]] + pages[i]);
        }
    }
    cout << best[budget] << '\n';
}
