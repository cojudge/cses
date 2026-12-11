import sys

def main():
    data = sys.stdin.buffer.read().split()
    t = int(data[0])
    out = []
    for i in range(t):
        y = int(data[1 + 2 * i])
        x = int(data[2 + 2 * i])
        z = max(y, x)
        if z % 2 == 0:
            v = z * z - x + 1 if y == z else (z - 1) * (z - 1) + y
        else:
            v = z * z - y + 1 if x == z else (z - 1) * (z - 1) + x
        out.append(v)
    sys.stdout.write('\n'.join(map(str, out)) + '\n')

main()
