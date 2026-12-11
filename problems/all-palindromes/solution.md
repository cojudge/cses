## Approach

Manacher's algorithm computes for every centre the radius of its longest palindrome in linear time: `d1[c]` for odd palindromes centred at `c` and `d2[c]` for even palindromes centred between `c-1` and `c`, reusing the mirror palindrome inside the rightmost range already covered instead of re-expanding. A palindrome ending at `r` is longest when its centre is as far left as possible while still reaching `r`, so one left-to-right sweep maintaining the earliest active odd centre (length `2*(r-c)+1`) and earliest active even centre (length `2*(r-c+1)`) yields the answer for every position; both pointers only move forward.

## Complexity Analysis

- **Time Complexity:** O(n) for Manacher's algorithm and the sweep
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def manacher_radii(s):
    """Return (d1, d2): d1[c] counts odd palindromes centred at c and
    d2[c] counts even palindromes centred between c-1 and c."""
    n = len(s)

    d1 = [0] * n
    left, right = 0, -1  # rightmost palindrome found so far is s[left..right]
    for c in range(n):
        k = 1 if c > right else min(d1[left + right - c], right - c + 1)
        while c - k >= 0 and c + k < n and s[c - k] == s[c + k]:
            k += 1
        d1[c] = k
        k -= 1
        if c + k > right:
            left, right = c - k, c + k

    d2 = [0] * n
    left, right = 0, -1
    for c in range(n):
        k = 0 if c > right else min(d2[left + right - c + 1], right - c + 1)
        while c - k - 1 >= 0 and c + k < n and s[c - k - 1] == s[c + k]:
            k += 1
        d2[c] = k
        k -= 1
        if c + k > right:
            left, right = c - k - 1, c + k

    return d1, d2


def main():
    tokens = sys.stdin.buffer.read().split()
    if not tokens:
        return
    s = tokens[0].decode()
    n = len(s)
    d1, d2 = manacher_radii(s)

    # For each right end r, the longest odd palindrome ending at r uses
    # the earliest centre c <= r whose palindrome reaches r, i.e.
    # c + d1[c] - 1 >= r; its length is 2*(r-c)+1. As r grows this
    # earliest such centre only moves forward. Even palindromes ending
    # at r behave the same way with d2 and length 2*(r-c+1).
    answers = []
    odd_lo = 0
    even_lo = 0
    for r in range(n):
        while odd_lo <= r and odd_lo + d1[odd_lo] - 1 < r:
            odd_lo += 1
        best = 2 * (r - odd_lo) + 1

        while even_lo <= r and even_lo + d2[even_lo] - 1 < r:
            even_lo += 1
        if even_lo <= r:
            best = max(best, 2 * (r - even_lo + 1))

        answers.append(str(best))

    sys.stdout.write(' '.join(answers) + '\n')


main()
```
