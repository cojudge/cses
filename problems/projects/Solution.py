import sys
from bisect import bisect_left


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    projects = sorted(zip(data[1::3], data[2::3], data[3::3]), key=lambda pr: pr[1])
    end_days = [end for _, end, _ in projects]

    # best[i] = maximum reward using only the first i projects (sorted by end day)
    best = [0] * (n + 1)
    for i, (start, end, reward) in enumerate(projects):
        compatible = bisect_left(end_days, start)  # projects ending strictly before `start`
        best[i + 1] = max(best[i], best[compatible] + reward)

    sys.stdout.write(f'{best[n]}\n')


main()
