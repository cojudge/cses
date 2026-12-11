import sys


def main():
    tokens = sys.stdin.buffer.read().split()
    if not tokens:
        return
    s = tokens[0]
    n = len(s)

    # pi[i] = length of the longest proper border of the prefix s[:i + 1].
    pi = [0] * n
    for i in range(1, n):
        j = pi[i - 1]
        while j > 0 and s[i] != s[j]:
            j = pi[j - 1]
        if s[i] == s[j]:
            j += 1
        pi[i] = j

    # pi[n - 1] is the longest border of the whole string. Every other
    # border is a border of that longest one, so following pi links from
    # pi[n - 1] visits all border lengths from large to small.
    borders = []
    length = pi[-1] if n else 0
    while length > 0:
        borders.append(length)
        length = pi[length - 1]

    borders.reverse()
    sys.stdout.write(' '.join(map(str, borders)) + '\n')


main()
