import sys
# ignores the window boundaries: uses min(span, k) for every board inside the window
d = sys.stdin.buffer.read().split()
n, k = int(d[0]), int(d[1]); h = [int(v) for v in d[2:2 + n]]
L = [0] * n; R = [0] * n; st = []
for i in range(n):
    while st and h[st[-1]] >= h[i]: st.pop()
    L[i] = st[-1] + 1 if st else 0; st.append(i)
st = []
for i in range(n - 1, -1, -1):
    while st and h[st[-1]] >= h[i]: st.pop()
    R[i] = st[-1] - 1 if st else n - 1; st.append(i)
v = [h[i] * min(R[i] - L[i] + 1, k) for i in range(n)]
from collections import deque
q = deque(); o = []
for i in range(n):
    while q and v[q[-1]] <= v[i]: q.pop()
    q.append(i)
    if q[0] <= i - k: q.popleft()
    if i >= k - 1: o.append(v[q[0]])
print(*o)
