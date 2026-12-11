import sys

# Plausible wrong solution: binary exponentiation with 32-bit signed
# overflow in every multiplication (as if done with Java ints), reducing
# modulo only at the very end. Large products overflow and corrupt the result.
MOD = 1000000007


def wrap32(x):
    x &= 0xFFFFFFFF
    return x - 0x100000000 if x >= 0x80000000 else x


def pow32(a, b):
    result = 1
    base = wrap32(a)
    while b > 0:
        if b & 1:
            result = wrap32(result * base)
        base = wrap32(base * base)
        b >>= 1
    return result % MOD


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    out = []
    idx = 1
    for _ in range(n):
        a = int(data[idx]); b = int(data[idx + 1]); idx += 2
        out.append(str(pow32(a, b)))
    sys.stdout.write("\n".join(out) + "\n")


main()
