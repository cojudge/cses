import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    values = data[1:n + 1]
    height = n - 1
    top = 0
    for i in range(n):
        # C(height, i) is odd iff i is a bitwise subset of height (Lucas)
        if i & height == i:
            top ^= int(values[i])
    sys.stdout.write(f'{top}\n')


main()
