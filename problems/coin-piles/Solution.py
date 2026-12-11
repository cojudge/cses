import sys

def main():
    data = sys.stdin.buffer.read().split()
    t = int(data[0])
    out = []
    for i in range(t):
        a = int(data[1 + 2 * i])
        b = int(data[2 + 2 * i])
        ok = (a + b) % 3 == 0 and 2 * a >= b and 2 * b >= a
        out.append("YES" if ok else "NO")
    sys.stdout.write('\n'.join(out) + '\n')

main()
