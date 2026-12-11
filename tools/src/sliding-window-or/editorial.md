## Approach

Or has no inverse, so a running value cannot drop the leaving element. Instead, simulate the window as a queue built from two stacks where every stack entry also stores the or of the entries below it. Pushing goes to the back stack; popping takes from the front stack, and when that is empty the back stack is moved over while recomputing the running ors. The or of the whole window is the or of the two top running values. Each element moves between the stacks at most once, so operations are amortised O(1). (Another option: split the array into blocks of length `k`; every window is a suffix of one block plus a prefix of the next.)

## Complexity Analysis

- **Time Complexity:** O(n) amortised
- **Space Complexity:** O(k)
