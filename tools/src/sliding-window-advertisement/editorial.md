## Approach

The best rectangle always has the height of its lowest board. For board `i`, let `[l, r]` be the maximal range in which it is the lowest (found with monotonic stacks). In the window starting at `s` (when it contains `i`), the widest rectangle of height `x[i]` has width `min(r, s+k−1) − max(l, s) + 1`. As a function of `s`, this is linear on at most three pieces, split where the left clipping starts (`s = l + 1`) and the right clipping stops (`s = r − k + 1`). So every board contributes at most three line segments `x[i]·width(s)` over ranges of `s`. The answer for window `s` is the maximum of all segments at `s`: insert them into a Li Chao tree that supports range insertion, then query every `s`. Areas reach `2·10^14`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n log² n)
- **Space Complexity:** O(n)
