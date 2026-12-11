import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    last_seen = {}
    window_start = 0
    total = 0
    for i in range(n):
        value = data[1 + i]
        previous = last_seen.get(value)
        if previous is not None and previous >= window_start:
            window_start = previous + 1
        last_seen[value] = i
        total += i - window_start + 1      # every start in [window_start, i] works
    print(total)


main()
