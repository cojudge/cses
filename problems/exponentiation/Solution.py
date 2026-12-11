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
