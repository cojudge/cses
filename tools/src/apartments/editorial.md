## Approach

Sort the desired sizes and the apartment sizes. Sweep both lists with two pointers. If the current apartment is too small for the current (smallest) applicant, no later applicant can use it either, so skip it. If it is too large, this applicant can never be satisfied by it or any bigger apartment, so skip the applicant. Otherwise match them: taking the smallest feasible apartment for the smallest applicant never hurts later matches.

## Complexity Analysis

- **Time Complexity:** O(n log n + m log m)
- **Space Complexity:** O(n + m)
