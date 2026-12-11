#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> sa(n), position(n + 1);
    for (int i = 0; i < n; i++) {
        cin >> sa[i];
        sa[i]--;
        position[sa[i]] = i;  // rank of suffix sa[i]
    }
    position[n] = -1;  // the empty suffix comes before every other suffix

    // Walk through the suffixes in sorted order. Suffixes p (earlier) and q (next) may share their
    // first letter only if the rest of p sorts before the rest of q; otherwise q needs a larger letter.
    string result(n, '?');
    char letter = 'a';
    result[sa[0]] = letter;
    for (int i = 1; i < n; i++) {
        int p = sa[i - 1], q = sa[i];
        if (position[p + 1] > position[q + 1]) letter++;
        if (letter > 'z') {
            cout << -1 << '\n';
            return 0;
        }
        result[q] = letter;
    }
    cout << result << '\n';
}
