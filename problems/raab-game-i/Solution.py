import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    t = data[0]
    out = []
    for i in range(t):
        n, a, b = data[1 + 3 * i: 4 + 3 * i]
        if a + b > n or (a == 0) != (b == 0):
            out.append("NO")
            continue
        k = a + b
        first = list(range(1, n + 1))
        second = list(range(a + 1, k + 1)) + list(range(1, a + 1)) + list(range(k + 1, n + 1))
        out.append("YES")
        out.append(' '.join(map(str, first)))
        out.append(' '.join(map(str, second)))
    sys.stdout.write('\n'.join(out) + '\n')

main()
