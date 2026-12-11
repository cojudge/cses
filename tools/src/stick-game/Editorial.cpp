#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, k;
    if (!(cin >> n >> k)) return 0;
    vector<int> moves(k);
    for (int i = 0; i < k; ++i) cin >> moves[i];

    // win[s] tells whether the player to move wins with s sticks.
    // A heap of 0 sticks is losing (no move exists); for s >= 1 the
    // position is winning exactly when some allowed removal p <= s
    // leaves a losing heap of size s - p.
    vector<char> win(n + 1, 0);
    string answer;
    answer.reserve(n);
    for (int s = 1; s <= n; ++s) {
        for (int p : moves) {
            if (p <= s && !win[s - p]) {
                win[s] = 1;
                break;
            }
        }
        answer.push_back(win[s] ? 'W' : 'L');
    }
    cout << answer << '\n';
    return 0;
}
