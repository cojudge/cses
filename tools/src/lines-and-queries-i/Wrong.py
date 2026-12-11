import sys
d = sys.stdin.read().split(); n = int(d[0]); i = 1; L = []; out = []
for _ in range(n):           # O(n^2) brute force: too slow
    if d[i] == '1': L.append((int(d[i + 1]), int(d[i + 2]))); i += 3
    else:
        x = int(d[i + 1]); i += 2; out.append(max(a * x + b for a, b in L))
print('\n'.join(map(str, out)))
