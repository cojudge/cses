## Approach

By Burnside's lemma the answer is the average, over the four rotations, of the number of grids each rotation fixes. A grid is fixed by a rotation iff all cells in each cycle of that rotation share a colour, so a rotation with `c` cycles fixes `2^c` grids. The identity has `n²` cycles. The half turn pairs up cells, giving `⌈n²/2⌉` cycles (the centre is alone when `n` is odd). The quarter turns group cells in fours, giving `⌈n²/4⌉` cycles each. The answer is `(2^{n²} + 2^{⌈n²/2⌉} + 2·2^{⌈n²/4⌉}) / 4` modulo `10^9+7`, dividing by 4 with a modular inverse. Exponents reach `10^18`, so use fast exponentiation (Python's `pow` handles big exponents; elsewhere reduce them modulo `p − 1`).

## Complexity Analysis

- **Time Complexity:** O(log n)
- **Space Complexity:** O(1)
