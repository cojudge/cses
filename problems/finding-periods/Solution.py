import sys


def main():
    tokens = sys.stdin.buffer.read().split()
    if not tokens:
        return
    s = tokens[0]
    n = len(s)

    # pi[i] = length of the longest proper border of the prefix s[:i+1].
    pi = [0] * n
    for i in range(1, n):
        j = pi[i - 1]
        while j > 0 and s[i] != s[j]:
            j = pi[j - 1]
        if s[i] == s[j]:
            j += 1
        pi[i] = j

    # A length p is a period exactly when n - p is a border length of
    # the whole string (border 0 corresponds to p = n). Following pi
    # links from pi[n-1] visits every border from large to small, so
    # the periods n - border come out in increasing order.
    periods = []
    length = pi[-1] if n else 0
    while length > 0:
        periods.append(n - length)
        length = pi[length - 1]
    periods.append(n)

    sys.stdout.write(' '.join(map(str, periods)) + '\n')


main()
