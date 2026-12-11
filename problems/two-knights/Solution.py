def main():
    n = int(input())
    out = []
    for k in range(1, n + 1):
        sq = k * k
        out.append(sq * (sq - 1) // 2 - 4 * (k - 1) * (k - 2))
    print('\n'.join(map(str, out)))

main()
