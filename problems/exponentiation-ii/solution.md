## Approach

The exponent `b^c` is far too large to build, but only its residue matters. If `a` is a multiple of the prime modulus `1_000_000_007`, the answer is `1` when the exponent is zero (`b = 0` and `c > 0`, since `0^0 = 1`) and `0` otherwise. Otherwise `a` is coprime to the modulus, so by Fermat's little theorem `a^k` modulo the prime depends only on `k` modulo `10^9+6`; compute `pow(b, c, MOD-1)` first and then raise `a` to that reduced exponent.

## Complexity Analysis

- **Time Complexity:** O(n log MOD) for n queries, a constant number of binary exponentiations each
- **Space Complexity:** O(1) besides input and output buffers

## Implementation

```python
import sys

MOD = 1_000_000_007


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    out = []
    idx = 1
    for _ in range(n):
        a = int(data[idx]); b = int(data[idx + 1]); c = int(data[idx + 2]); idx += 3
        if a % MOD == 0:
            # The result is 1 only for a zero exponent, i.e. b == 0 and
            # c > 0 (remember 0^0 = 1); every positive exponent gives 0.
            out.append("1" if (b == 0 and c > 0) else "0")
        else:
            # MOD is prime and a is not a multiple of it, so by Fermat's
            # little theorem a^k mod MOD depends only on k modulo MOD-1.
            exponent = pow(b, c, MOD - 1)
            out.append(str(pow(a, exponent, MOD)))
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))


main()
```
