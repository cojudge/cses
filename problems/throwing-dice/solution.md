## Approach

Let `f[s]` be the number of ways to reach sum `s`. Considering the last throw gives `f[s] = f[s-1] + ... + f[s-6]`, with `f[0] = 1` and `f` of a negative sum equal to `0`. The vector `[f[s], f[s-1], ..., f[s-5]]` advances by a fixed 6x6 companion matrix (first row all ones, subdiagonal ones), so raise that matrix to the power `n` by binary exponentiation and apply it to the initial state at `s = 0`, all modulo `1_000_000_007`.

## Complexity Analysis

- **Time Complexity:** O(6^3 log n) for matrix exponentiation
- **Space Complexity:** O(6^2) = O(1)

## Implementation

```python
import sys

MOD = 1_000_000_007
SIZE = 6


def mat_mul(left, right):
    out = [[0] * SIZE for _ in range(SIZE)]
    for i in range(SIZE):
        for k in range(SIZE):
            if left[i][k]:
                # Row i of the product accumulates left[i][k] * row k.
                factor = left[i][k]
                for j in range(SIZE):
                    out[i][j] = (out[i][j] + factor * right[k][j]) % MOD
    return out


def mat_vec_mul(mat, vec):
    return [sum(mat[i][j] * vec[j] for j in range(SIZE)) % MOD for i in range(SIZE)]


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])

    # State [f(s), f(s-1), ..., f(s-5)] where f(0) = 1 and f(negative) = 0.
    # One transition replaces f(s+1) by the sum of the previous six values
    # and shifts the older values down.
    transition = [[1] * SIZE]
    for i in range(1, SIZE):
        row = [0] * SIZE
        row[i - 1] = 1
        transition.append(row)

    state = [1, 0, 0, 0, 0, 0]  # state at s = 0
    exp = n
    mat = transition
    while exp > 0:
        if exp & 1:
            state = mat_vec_mul(mat, state)
        exp >>= 1
        if exp:
            mat = mat_mul(mat, mat)
    sys.stdout.write(str(state[0]) + "\n")


main()
```
