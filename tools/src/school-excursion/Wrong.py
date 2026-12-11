import sys
from collections import Counter

# Plausible wrong solution: it only marks the component sizes
# themselves as achievable, forgetting sums of several components.
data = sys.stdin.buffer.read().split()
if data:
    n, m = int(data[0]), int(data[1])
    parent = list(range(n + 1))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    idx = 2
    for _ in range(m):
        a, b = int(data[idx]), int(data[idx + 1])
        idx += 2
        parent[find(a)] = find(b)

    sizes = set(Counter(find(i) for i in range(1, n + 1)).values())
    answer = ''.join('1' if i in sizes else '0' for i in range(1, n + 1))
    sys.stdout.write(answer + "\n")
