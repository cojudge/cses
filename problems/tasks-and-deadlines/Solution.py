import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    durations = sorted(int(v) for v in data[1:1 + 2 * n:2])
    deadline_sum = sum(int(v) for v in data[2:2 + 2 * n:2])

    clock = 0
    total_finish = 0
    for duration in durations:       # shortest job first minimises the sum of finishing times
        clock += duration
        total_finish += clock
    print(deadline_sum - total_finish)


main()
