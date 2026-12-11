import sys
d = sys.stdin.buffer.read().split()
n = int(d[0])
v = list(map(int, d[1:1+n]))
st = []
out = []
for i, x in enumerate(v):
    while st and v[st[-1]] > x:
        st.pop()
    out.append(st[-1] + 1 if st else 0)
    st.append(i)
print(' '.join(map(str, out)))
