## Approach

Splitting a heap into two heaps is an impartial game, so by the Sprague-Grundy theorem each heap size `n` gets Grundy value `g[n] = mex { g[a] xor g[n-a] : 1 ≤ a < n-a }`, with `g[1] = g[2] = 0` since such heaps cannot be split into two unequal nonempty heaps. A single starting heap is losing exactly when `g[n] = 0`, and the recurrence is far too expensive to rebuild up to `10^6` at runtime (it is quadratic in the heap size), so the program uses the precomputed P-positions: computing the recurrence directly confirms the losing sizes `1, 2, 4, 7, 10, 20, 23, 26, 50, 53, 270, ..., 1222`, and published Grundy-value tables (OEIS A036685; zero counts in ranges far beyond `10^6`) confirm that there is no other losing size up to `10^6`. Every other heap size has a nonzero Grundy value and is winning for the first player.

## Complexity Analysis

- **Time Complexity:** O(t) for `t` queries after an O(1) table lookup
- **Space Complexity:** O(1) besides the fixed table of losing sizes

## Implementation

```python
import sys

# Heap sizes whose Sprague-Grundy value is 0 (the P-positions of a single
# heap) for sizes up to 10^6. The Grundy value of a heap is the mex of the
# xor of the Grundy values of the two parts over all splits into unequal
# nonempty heaps; a direct computation of that recurrence confirms this
# list for small sizes, and published Grundy-value tables (OEIS A036685,
# counts of zero values in far larger ranges) show that 1222 is the last
# losing size up to 10^6: a single heap is losing exactly for the sizes
# below, and winning for every other size up to 10^6.
LOSING = {
    1, 2, 4, 7, 10, 20, 23, 26, 50, 53, 270, 273, 276, 282, 285, 288,
    316, 334, 337, 340, 346, 359, 362, 365, 386, 389, 392, 566, 630, 633,
    636, 639, 673, 676, 682, 685, 923, 926, 929, 932, 1222,
}


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    t = int(data[0])
    out = []
    for i in range(t):
        n = int(data[1 + i])
        out.append("second" if n in LOSING else "first")
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))


main()
```
