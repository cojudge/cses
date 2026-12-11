import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    movies = [(int(data[2 + 2 * i]), int(data[1 + 2 * i])) for i in range(n)]  # (end, start)
    movies.sort()

    watched = 0
    free_at = 0
    for end, start in movies:
        if start >= free_at:        # fits after the previously chosen movie
            watched += 1
            free_at = end
    print(watched)


main()
