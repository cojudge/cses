## Approach

Let `d` be the number of distinct characters in the whole string; a special substring is one in which each of these `d` characters occurs the same positive number of times. For a prefix, form the difference vector of character counts relative to one fixed reference character. The substring between two prefixes has all non-reference counts equal exactly when the two difference vectors agree, and it is special exactly when additionally its length is a multiple of `d` (which forces the reference character's count to match and be positive). Hashing the difference vector with random 64-bit coefficients maintained in O(1) per character (a non-reference letter adds its coefficient, the reference subtracts their sum) and counting equal hashes per index modulo `d` therefore counts all special substrings.

## Complexity Analysis

- **Time Complexity:** O(n) expected time for the hash-map counting
- **Space Complexity:** O(n)

## Implementation

```python
import sys

MASK64 = (1 << 64) - 1


def main():
    tokens = sys.stdin.buffer.read().split()
    if not tokens:
        return
    s = tokens[0]
    n = len(s)

    present = sorted({byte - 97 for byte in s if 97 <= byte <= 122})
    distinct = len(present)
    if distinct == 0:
        sys.stdout.write("0\n")
        return
    ref = present[-1]

    # Random 64-bit coefficients per letter (deterministic seed).
    import random

    rng = random.Random(20240817)
    coeff = [rng.getrandbits(64) for _ in range(26)]
    coeff_sum = sum(coeff[c] for c in present if c != ref) & MASK64

    # Prefix difference vector: for each non-reference letter c,
    # pref[c] - pref[ref]. Its hash is maintained in O(1) per
    # character: a non-reference letter adds its coefficient, the
    # reference letter subtracts the sum of all coefficients.
    # A substring is special iff its endpoint difference vectors are
    # equal and its length is a multiple of `distinct` (which then
    # forces every distinct letter to appear equally often, > 0).
    counts = {(0, 0): 1}
    hash_value = 0
    answer = 0
    for i, byte in enumerate(s, start=1):
        c = byte - 97
        if c < 0 or c >= 26:
            continue
        if c == ref:
            hash_value = (hash_value - coeff_sum) & MASK64
        else:
            hash_value = (hash_value + coeff[c]) & MASK64
        key = (hash_value, i % distinct)
        prev = counts.get(key, 0)
        answer += prev
        counts[key] = prev + 1

    sys.stdout.write(str(answer) + "\n")


main()
```
