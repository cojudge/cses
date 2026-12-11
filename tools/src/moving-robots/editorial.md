## Approach

By linearity of expectation, the expected number of empty squares is the sum over all 64 squares of the probability that the square ends up empty. For each starting square, a DP over the `k` steps (spreading each cell's probability equally over its legal neighbours) gives the probability that that robot ends on any given target square. Robots are independent, so a target square is empty with probability equal to the product over all starting squares of one minus that ending probability; summing these products over all targets gives the answer.

## Complexity Analysis

- **Time Complexity:** O(k · 64^2) for the robot distributions, plus O(64^2) for the empty probabilities
- **Space Complexity:** O(64^2)
