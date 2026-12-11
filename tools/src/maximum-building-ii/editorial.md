## Approach

Treat each row in turn as the bottom of a histogram whose bar heights are the runs of consecutive `.` cells upward. With monotone stacks, each column `j` is the designated (leftmost) minimum of the intervals where it is the minimum: the previous strictly smaller bar bounds the left choices `A` and the next smaller-or-equal bar bounds the right choices `B`. The numbers of such intervals of each width containing `j` form a trapezoid `f(w)`, contributed to every height `1..h[j]`. Trapezoids are added through difference arrays (second differences over width, range updates over height) in O(1) per column, and two prefix sweeps reconstruct all counts.

## Complexity Analysis

- **Time Complexity:** O(nm) for the histogram sweeps and difference-array reconstruction
- **Space Complexity:** O(nm)
