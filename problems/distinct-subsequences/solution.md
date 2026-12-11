## Approach

Let `dp` be the number of distinct subsequences of the processed prefix, including the empty subsequence. Appending a new character `c` doubles `dp`: every old subsequence either stays as it is or gains `c` at the end. The second batch duplicates exactly the subsequences that were already created when `c` last appeared, whose count is the `dp` value from just before that previous occurrence; storing that value per letter (there are only 26) and subtracting it on each occurrence removes the duplicates, all modulo `1\,000\,000\,007`. Subtracting the empty subsequence at the end gives the answer.

## Complexity Analysis

- **Time Complexity:** O(n), one pass over the string
- **Space Complexity:** O(1) (26 stored values)

## Implementation

```python
import sys

MOD = 1_000_000_007


def main():
    tokens = sys.stdin.buffer.read().split()
    if not tokens:
        return
    s = tokens[0]

    # dp = number of distinct subsequences of the processed prefix,
    # including the empty subsequence.
    # When character c is appended, every old subsequence can take c at
    # the end, doubling dp. The subsequences created this way at the
    # previous occurrence of c would be duplicated; their count is the
    # dp value from just before that previous occurrence, stored in
    # last[c] when that occurrence was processed.
    dp = 1
    last = [0] * 26
    for byte in s:
        c = byte - 97  # 'a'..'z'
        new_dp = (2 * dp - last[c]) % MOD
        last[c] = dp
        dp = new_dp

    sys.stdout.write(str((dp - 1) % MOD) + "\n")


main()
```
