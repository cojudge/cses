import sys
d = sys.stdin.read().split(); n = int(d[0]); i = 1; L = []; out = []
for _ in range(n):           # ignores the active ranges
    if d[i] == '1': L.append((int(d[i + 1]), int(d[i + 2]))); i += 5
    else:
        x = int(d[i + 1]); i += 2; out.append(str(max(a * x + b for a, b in L)) if L else 'NO')
print('\n'.join(out))
