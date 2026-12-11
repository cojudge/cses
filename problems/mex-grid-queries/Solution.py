import sys


def main():
    data = sys.stdin.buffer.read().split()
    if len(data) < 2:
        return
    y, x = int(data[0]), int(data[1])

    # Switching to zero-based coordinates i = y - 1, j = x - 1, the
    # entry of the grid is i XOR j. Indeed, the entries to the left
    # are the values i XOR j' for j' < j and the entries above are
    # i' XOR j for i' < i; the value i XOR j is absent from both sets
    # (it would require j' = j or i' = i), and every smaller value is
    # forced by considering the highest bit where such a value and
    # i XOR j differ.
    sys.stdout.write(str((y - 1) ^ (x - 1)) + "\n")


main()
