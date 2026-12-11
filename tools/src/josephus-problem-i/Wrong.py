n = int(input())
print(' '.join(map(str, list(range(2, n + 1, 2)) + list(range(1, n + 1, 2)))))
