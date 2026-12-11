import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    last_seen = {}                # song id -> index of its latest occurrence
    window_start = 0
    best = 0
    for i in range(n):
        song = data[1 + i]
        previous = last_seen.get(song)
        if previous is not None and previous >= window_start:
            window_start = previous + 1       # drop everything up to the earlier copy
        last_seen[song] = i
        best = max(best, i - window_start + 1)
    print(best)


main()
