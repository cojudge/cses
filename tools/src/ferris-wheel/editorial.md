## Approach

Sort the weights. The heaviest remaining child must ride in some gondola, and the best partner for them is the lightest remaining child: if even that pair is too heavy, nobody can join them. So repeatedly take the heaviest child, add the lightest one if the pair fits, and count a gondola. This two-pointer greedy is optimal by an exchange argument.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
