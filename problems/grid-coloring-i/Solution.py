import sys

def main():
    data = sys.stdin.read().split()
    n, m = int(data[0]), int(data[1])
    out = []
    for i in range(n):
        row = data[2 + i]
        line = []
        for j in range(m):
            pair = 'AB' if (i + j) % 2 == 0 else 'CD'
            line.append(pair[0] if row[j] != pair[0] else pair[1])
        out.append(''.join(line))
    sys.stdout.write('\n'.join(out) + '\n')

main()
