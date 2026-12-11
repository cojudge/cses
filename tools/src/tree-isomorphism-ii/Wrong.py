import sys

# Naive attempt: compare only the sorted degree sequences, which is
# necessary but not sufficient for (unrooted) isomorphism.
data = list(map(int, sys.stdin.buffer.read().split()))
t = data[0]
pos = 1
out = []
for _ in range(t):
    n = data[pos]
    pos += 1
    degree_seqs = []
    for _tree in range(2):
        degree = [0] * (n + 1)
        for _ in range(n - 1):
            a, b = data[pos], data[pos + 1]
            pos += 2
            degree[a] += 1
            degree[b] += 1
        degree_seqs.append(sorted(degree[1:]))
    out.append('YES' if degree_seqs[0] == degree_seqs[1] else 'NO')
sys.stdout.write('\n'.join(out) + ('\n' if out else ''))
