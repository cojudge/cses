import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, target = int(data[0]), int(data[1])
    position_of = {}                      # value -> 1-based position seen so far
    for i in range(n):
        value = int(data[2 + i])
        partner = position_of.get(target - value)
        if partner is not None:
            sys.stdout.write(f"{partner} {i + 1}\n")
            return
        position_of[value] = i + 1
    sys.stdout.write("IMPOSSIBLE\n")


main()
