## Approach

A rectangle admits an L-tromino tiling exactly when its area is divisible by 3, both sides are at least 2, and it is not 3 by odd or odd by 3. Rectangles with an even side facing a multiple of 3 are tiled by 2x3 and 3x2 blocks, each split into two L-trominoes. The remaining tileable rectangles (for example 9x5, 9x7, 9x9 and their transposes, given as fixed special blocks) are handled by splitting the rectangle along a full horizontal or vertical line into two smaller tileable rectangles and tiling those recursively, until only block rectangles and special blocks remain. Finally each tromino is lettered greedily with a letter unused by its already-lettered neighbours — a tromino has at most 8 neighbouring trominoes, so one of the 26 letters always remains.

## Complexity Analysis

- **Time Complexity:** O(nm) per test case to emit the trominoes and letter them
- **Space Complexity:** O(nm)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int gn, gm;
vector<array<int, 3>> trominoes;

bool tileable(int n, int m) {
    if (n < 2 || m < 2) return false;
    if ((n * m) % 3 != 0) return false;
    if (n == 3 && m % 2 == 1) return false;
    if (m == 3 && n % 2 == 1) return false;
    return true;
}

void add_tromino(int r1, int c1, int r2, int c2, int r3, int c3) {
    trominoes.push_back({r1 * gm + c1, r2 * gm + c2, r3 * gm + c3});
}

void add_block_2x3(int r, int c) {
    add_tromino(r, c, r, c + 1, r + 1, c);
    add_tromino(r, c + 2, r + 1, c + 1, r + 1, c + 2);
}

void add_block_3x2(int r, int c) {
    add_tromino(r, c, r + 1, c, r, c + 1);
    add_tromino(r + 1, c + 1, r + 2, c, r + 2, c + 1);
}

const vector<string> TEMPLATE_9X5 = {
    "AABCC",
    "DABBC",
    "DDEFF",
    "GEEHF",
    "GGHHI",
    "JKKII",
    "JJKLL",
    "MNNOL",
    "MMNOO"
};
const vector<string> TEMPLATE_9X7 = {
    "AABBCDD",
    "EAFBCCD",
    "EEFFGHH",
    "IIJGGKH",
    "LIJJKKM",
    "LLNOOMM",
    "PPNNOQQ",
    "RPSTTUQ",
    "RRSSTUU"
};
const vector<string> TEMPLATE_9X9 = {
    "AABBCCDEE",
    "FAGBHCDDE",
    "FFGGHHIJJ",
    "KKLLMIINJ",
    "OKPLMMNNQ",
    "OOPPRSSQQ",
    "TTUURRSVV",
    "WTXUYZZaV",
    "WWXXYYZaa"
};

void place_template(const vector<string>& tmpl, int top, int left, bool transposed) {
    map<char, vector<int>> groups;
    for (int r = 0; r < (int)tmpl.size(); ++r) {
        for (int c = 0; c < (int)tmpl[r].size(); ++c) {
            int cell_row = transposed ? top + c : top + r;
            int cell_col = transposed ? left + r : left + c;
            groups[tmpl[r][c]].push_back(cell_row * gm + cell_col);
        }
    }
    for (auto& kv : groups) {
        array<int, 3> tri = {kv.second[0], kv.second[1], kv.second[2]};
        trominoes.push_back(tri);
    }
}

// Tile the sub-rectangle with top-left corner (r, c) and size h x w,
// which must be one of the tileable shapes. Rectangles that are not
// directly partitioned into 2x3 / 3x2 blocks (or one of the special
// blocks below) are split along a full line into two smaller
// tileable rectangles, which are tiled recursively.
void tile(int r, int c, int h, int w) {
    if (h % 2 == 0 && w % 3 == 0) {
        for (int rr = r; rr < r + h; rr += 2)
            for (int cc = c; cc < c + w; cc += 3) add_block_2x3(rr, cc);
        return;
    }
    if (w % 2 == 0 && h % 3 == 0) {
        for (int rr = r; rr < r + h; rr += 3)
            for (int cc = c; cc < c + w; cc += 2) add_block_3x2(rr, cc);
        return;
    }
    if (h == 9 && w == 5) { place_template(TEMPLATE_9X5, r, c, false); return; }
    if (h == 9 && w == 7) { place_template(TEMPLATE_9X7, r, c, false); return; }
    if (h == 9 && w == 9) { place_template(TEMPLATE_9X9, r, c, false); return; }
    if (h == 5 && w == 9) { place_template(TEMPLATE_9X5, r, c, true); return; }
    if (h == 7 && w == 9) { place_template(TEMPLATE_9X7, r, c, true); return; }

    for (int ph = 1; ph < h; ++ph) {
        if (tileable(ph, w) && tileable(h - ph, w)) {
            tile(r, c, ph, w);
            tile(r + ph, c, h - ph, w);
            return;
        }
    }
    for (int pw = 1; pw < w; ++pw) {
        if (tileable(h, pw) && tileable(h, w - pw)) {
            tile(r, c, h, pw);
            tile(r, c + pw, h, w - pw);
            return;
        }
    }
}

vector<string> solve_one(int n, int m) {
    gn = n;
    gm = m;
    trominoes.clear();
    tile(0, 0, n, m);

    vector<vector<int>> id(n, vector<int>(m, -1));
    for (int t = 0; t < (int)trominoes.size(); ++t)
        for (int cell : trominoes[t]) id[cell / m][cell % m] = t;

    // Greedily letter each tromino with a letter unused by its
    // already-lettered neighbours (at most 8 neighbours, 26 letters).
    vector<char> letter_of(trominoes.size(), 0);
    const int dr[4] = {1, -1, 0, 0};
    const int dc[4] = {0, 0, 1, -1};
    for (int t = 0; t < (int)trominoes.size(); ++t) {
        bool used[26] = {};
        for (int cell : trominoes[t]) {
            int r = cell / m, c = cell % m;
            for (int d = 0; d < 4; ++d) {
                int nr = r + dr[d], nc = c + dc[d];
                if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
                int nb = id[nr][nc];
                if (nb != t && letter_of[nb]) used[letter_of[nb] - 'A'] = true;
            }
        }
        for (int k = 0; k < 26; ++k) {
            if (!used[k]) {
                letter_of[t] = char('A' + k);
                break;
            }
        }
    }

    vector<string> rows(n, string(m, ' '));
    for (int r = 0; r < n; ++r)
        for (int c = 0; c < m; ++c) rows[r][c] = letter_of[id[r][c]];
    return rows;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    if (!(cin >> t)) return 0;
    for (int tc = 0; tc < t; ++tc) {
        int n, m;
        cin >> n >> m;
        if (!tileable(n, m)) {
            cout << "NO\n";
            continue;
        }
        cout << "YES\n";
        for (const string& row : solve_one(n, m)) cout << row << '\n';
    }
    return 0;
}
```
