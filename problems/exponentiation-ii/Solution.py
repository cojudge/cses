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
