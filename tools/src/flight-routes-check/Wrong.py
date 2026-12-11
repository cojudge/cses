import sys
# only checks that city 1 reaches every city
d = sys.stdin.buffer.read().split()
n, m = int(d[0]), int(d[1])
adj = [[] for _ in range(n + 1)]
for i in range(m): adj[int(d[2 + 2 * i])].append(int(d[3 + 2 * i]))
s = [False] * (n + 1); s[1] = True; st = [1]
while st:
    v = st.pop()
    for u in adj[v]:
        if not s[u]: s[u] = True; st.append(u)
for v in range(2, n + 1):
    if not s[v]: print('NO'); print(1, v); sys.exit()
print('YES')
