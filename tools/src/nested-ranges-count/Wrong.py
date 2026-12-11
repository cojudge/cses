import sys
d = sys.stdin.buffer.read().split()
n = int(d[0])
x = [int(v) for v in d[1:1+2*n:2]]
y = [int(v) for v in d[2:2+2*n:2]]
order = sorted(range(n), key=lambda i: (x[i], y[i]))
ys = sorted(set(y))
rk = {v: i + 1 for i, v in enumerate(ys)}
m = len(ys)
def run(seq, ge):
    bit = [0] * (m + 2)
    res = [0] * n
    for t, i in enumerate(seq):
        r = rk[y[i]]
        s = 0
        j = r if not ge else r - 1
        while j > 0:
            s += bit[j]; j -= j & -j
        res[i] = s if not ge else t - s
        j = r
        while j <= m:
            bit[j] += 1; j += j & -j
    return res
a = run(order[::-1], False)
b = run(order, True)
print(' '.join(map(str, a)))
print(' '.join(map(str, b)))
