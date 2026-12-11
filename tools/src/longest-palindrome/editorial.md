## Approach

Manacher's algorithm computes, for every possible centre, the radius of the longest palindrome around it in total linear time. Odd palindromes (centres on characters) and even palindromes (centres between characters) are handled in two passes. Each pass remembers the rightmost palindrome found so far: a centre inside that range inherits a radius from its mirror image, and only the part sticking out of the range is expanded by direct comparison. The largest radius over both passes gives a longest palindromic substring, which is then printed.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)
