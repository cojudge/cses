import sys

# Naive attempt: only the two endpoint characters are compared.
data = sys.stdin.buffer.read().split()
n, m = int(data[0]), int(data[1])
s = list(data[2].decode())
pos = 3
out = []
for _ in range(m):
    if data[pos] == b'1':
        s[int(data[pos + 1]) - 1] = data[pos + 2].decode()
        pos += 3
    else:
        a, b = int(data[pos + 1]) - 1, int(data[pos + 2]) - 1
        out.append('YES' if s[a] == s[b] else 'NO')
        pos += 3
sys.stdout.write('\n'.join(out) + ('\n' if out else ''))
