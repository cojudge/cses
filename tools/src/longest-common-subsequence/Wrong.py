n, m = map(int, input().split())
a = input().split()
b = input().split()
L = [[0] * (m + 1) for _ in range(n + 1)]
for i in range(n):
    for j in range(m):
        L[i + 1][j + 1] = L[i][j] + 1 if a[i] == b[j] else max(L[i][j + 1], L[i + 1][j])
i, j = n, m
res = []
while i and j:
    if a[i - 1] == b[j - 1]:
        res.append(a[i - 1]); i -= 1; j -= 1
    elif L[i - 1][j] >= L[i][j - 1]:
        i -= 1
    else:
        j -= 1
print(L[n][m])
print(' '.join(res))  # forgot to reverse
