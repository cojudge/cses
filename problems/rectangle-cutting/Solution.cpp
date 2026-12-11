#include <bits/stdc++.h>
using namespace std;

int main() {
    int a, b;
    cin >> a >> b;
    const int INF = INT_MAX / 2;
    vector<vector<int>> moves(a + 1, vector<int>(b + 1, INF));
    for (int h = 1; h <= a; h++) {
        for (int w = 1; w <= b; w++) {
            if (h == w) {
                moves[h][w] = 0;  // already a square
                continue;
            }
            for (int cut = 1; cut < h; cut++) {  // horizontal cut
                moves[h][w] = min(moves[h][w], moves[cut][w] + moves[h - cut][w] + 1);
            }
            for (int cut = 1; cut < w; cut++) {  // vertical cut
                moves[h][w] = min(moves[h][w], moves[h][cut] + moves[h][w - cut] + 1);
            }
        }
    }
    cout << moves[a][b] << '\n';
}
