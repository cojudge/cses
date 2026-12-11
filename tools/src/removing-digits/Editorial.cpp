#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> steps(n + 1, INT_MAX);
    steps[0] = 0;
    for (int value = 1; value <= n; value++) {
        for (int rest = value; rest > 0; rest /= 10) {
            int digit = rest % 10;
            if (digit > 0) steps[value] = min(steps[value], steps[value - digit] + 1);
        }
    }
    cout << steps[n] << '\n';
}
