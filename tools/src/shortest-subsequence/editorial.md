## Approach

Build the answer one character at a time from left to right. From any position in the sequence, choosing the next character advances to its next occurrence; a later position can never make the shortest absent subsequence of the remaining suffix longer, so at each step it is optimal to choose a character whose next occurrence is farthest away (or a missing character, which finishes the answer). Scanning until all four letters have appeared finds exactly those farthest first occurrences — the letter completing the round is the farthest — so each round appends that letter and continues after it, and the final partial round contributes a letter that never appears. The result is a shortest absent subsequence.

## Complexity Analysis

- **Time Complexity:** O(n) for the single scan in rounds
- **Space Complexity:** O(1) besides the output
