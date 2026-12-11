import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m, k = int(data[0]), int(data[1]), int(data[2])
    wanted = sorted(map(int, data[3:3 + n]))
    sizes = sorted(map(int, data[3 + n:3 + n + m]))

    matched = 0
    i = j = 0
    while i < n and j < m:
        if sizes[j] < wanted[i] - k:
            j += 1          # apartment too small for this and every later applicant
        elif sizes[j] > wanted[i] + k:
            i += 1          # applicant cannot be satisfied by this or any larger apartment
        else:
            matched += 1
            i += 1
            j += 1
    print(matched)


main()
