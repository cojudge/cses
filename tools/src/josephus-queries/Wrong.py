import sys
# treats odd n like even n when relabelling
def f(n, k):
    if n == 1: return 1
    if k <= n // 2: return 2 * k
    return 2 * f((n + 1) // 2, k - n // 2) - 1
d = sys.stdin.buffer.read().split()
print('\n'.join(str(f(int(d[1 + 2 * i]), int(d[2 + 2 * i]))) for i in range(int(d[0]))))
