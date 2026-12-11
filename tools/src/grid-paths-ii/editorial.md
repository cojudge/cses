## Approach

The number of monotone paths between two squares is a binomial coefficient, evaluated with factorials up to `2n` and inverse factorials. Sort the traps by coordinate sum, so that any trap that can precede another on a monotone path comes earlier. For each trap in this order, the paths from the start to it that avoid all traps equal all paths to it minus, for each earlier reachable trap, the paths through that trap (its avoiding count times the paths from there on). Subtracting the analogous contributions of all traps from the total number of paths to `(n, n)` leaves exactly the paths avoiding every trap, modulo `1\,000\,000\,007`.

## Complexity Analysis

- **Time Complexity:** O(n) for the factorials and O(m^2) for the trap DP
- **Space Complexity:** O(n + m)
