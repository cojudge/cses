## Approach

Maintain a stack of indices with strictly increasing values. For a new element, pop every stack entry whose value is greater than or equal to it: such an entry can never be the nearest strictly smaller element for this element or any later one, because the new element is closer and not larger. The stack top after popping, if any, is the answer; then push the current index. Popping only entries `>` instead of `>=` would wrongly accept equal values.

## Complexity Analysis

- **Time Complexity:** O(n) amortised
- **Space Complexity:** O(n)
