import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    events = []
    for i in range(n):
        arrive = int(data[1 + 2 * i])
        leave = int(data[2 + 2 * i])
        events.append((arrive, 1))
        events.append((leave, -1))
    events.sort()

    present = best = 0
    for _, change in events:
        present += change
        best = max(best, present)
    print(best)


main()
