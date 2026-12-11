## Approach

The best rectangle always has the height of its lowest board. For board `i`, let `[l, r]` be the maximal range in which it is the lowest (found with monotonic stacks). In the window starting at `s` (when it contains `i`), the widest rectangle of height `x[i]` has width `min(r, s+k−1) − max(l, s) + 1`. As a function of `s`, this is linear on at most three pieces, split where the left clipping starts (`s = l + 1`) and the right clipping stops (`s = r − k + 1`). So every board contributes at most three line segments `x[i]·width(s)` over ranges of `s`. The answer for window `s` is the maximum of all segments at `s`: insert them into a Li Chao tree that supports range insertion, then query every `s`. Areas reach `2·10^14`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n log² n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

// Li Chao tree for maximum over integer x in [0, size), supporting lines restricted to ranges.
struct LiChao {
    struct Line {
        long long slope, intercept;
        long long at(long long x) const { return slope * x + intercept; }
    };
    int size;
    vector<Line> line;
    vector<bool> used;
    explicit LiChao(int n) : size(n), line(4 * n), used(4 * n, false) {}

    // Insert a line into the subtree of `node`, which covers [lo, hi].
    void addLine(int node, int lo, int hi, Line cand) {
        if (!used[node]) { used[node] = true; line[node] = cand; return; }
        int mid = (lo + hi) / 2;
        bool betterLeft = cand.at(lo) > line[node].at(lo);
        bool betterMid = cand.at(mid) > line[node].at(mid);
        if (betterMid) swap(cand, line[node]);   // keep the winner at mid in this node
        if (lo == hi) return;
        if (betterLeft != betterMid) addLine(2 * node, lo, mid, cand);   // they cross on the left
        else addLine(2 * node + 1, mid + 1, hi, cand);                    // ... or on the right
    }
    // Insert the line only for x in [from, to].
    void addSegment(int node, int lo, int hi, int from, int to, Line cand) {
        if (to < lo || hi < from) return;
        if (from <= lo && hi <= to) { addLine(node, lo, hi, cand); return; }
        int mid = (lo + hi) / 2;
        addSegment(2 * node, lo, mid, from, to, cand);
        addSegment(2 * node + 1, mid + 1, hi, from, to, cand);
    }
    long long best(int x) const {
        long long result = 0;
        int node = 1, lo = 0, hi = size - 1;
        while (true) {
            if (used[node]) result = max(result, line[node].at(x));
            if (lo == hi) return result;
            int mid = (lo + hi) / 2;
            if (x <= mid) { node = 2 * node; hi = mid; }
            else { node = 2 * node + 1; lo = mid + 1; }
        }
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<long long> height(n);
    for (auto &h : height) cin >> h;

    // spanLeft[i]..spanRight[i]: maximal range where board i is the lowest (monotonic stacks).
    vector<int> spanLeft(n), spanRight(n), stack;
    for (int i = 0; i < n; i++) {
        while (!stack.empty() && height[stack.back()] >= height[i]) stack.pop_back();
        spanLeft[i] = stack.empty() ? 0 : stack.back() + 1;
        stack.push_back(i);
    }
    stack.clear();
    for (int i = n - 1; i >= 0; i--) {
        while (!stack.empty() && height[stack.back()] >= height[i]) stack.pop_back();
        spanRight[i] = stack.empty() ? n - 1 : stack.back() - 1;
        stack.push_back(i);
    }

    int windows = n - k + 1;
    LiChao tree(windows);
    for (int i = 0; i < n; i++) {
        int l = spanLeft[i], r = spanRight[i];
        // Window starts s that contain board i.
        int first = max(0, i - k + 1), last = min(i, windows - 1);
        // Width in window s is min(r, s + k - 1) - max(l, s) + 1. The two clippings switch on
        // at s = l + 1 (left side) and off at s = r - k + 1 (right side): split there.
        vector<int> bounds = {first, l + 1, r - k + 1, last + 1};
        sort(bounds.begin() + 1, bounds.begin() + 3);
        for (int piece = 0; piece < 3; piece++) {
            int from = max(first, bounds[piece]), to = min(last, bounds[piece + 1] - 1);
            if (from > to) continue;
            bool clipLeft = from > l, clipRight = from < r - k + 1;
            long long slope = (long long)clipRight - (long long)clipLeft;
            long long constant = (clipRight ? k - 1 : r) - (clipLeft ? 0 : l) + 1;
            tree.addSegment(1, 0, windows - 1, from, to, {height[i] * slope, height[i] * constant});
        }
    }
    for (int s = 0; s < windows; s++) cout << tree.best(s) << (s + 1 == windows ? '\n' : ' ');
}
```
