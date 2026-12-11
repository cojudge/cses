## Approach

Evaluate each power by binary exponentiation: square the base while scanning the bits of the exponent from least to most significant, multiplying into the answer whenever a bit is set, and reduce modulo 1_000_000_007 after every multiplication. Since the modulus is below 2^30, products of two residues fit safely in 64 bits. The empty product gives the convention 0^0 = 1 automatically.

## Complexity Analysis

- **Time Complexity:** O(n log b) for n queries, about 30 multiplications per query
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
        a = int(data[idx]); b = int(data[idx + 1]); idx += 2
        # Python's built-in modular exponentiation performs binary
        # exponentiation in C and defines pow(0, 0, MOD) == 1.
        out.append(str(pow(a, b, MOD)))
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))


main()
```
