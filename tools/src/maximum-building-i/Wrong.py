import sys

# Plausible wrong solution: it finds the largest all-empty square
# instead of the largest all-empty rectangle.
data = sys.stdin.buffer.read().split()
if data:
    n, m = int(data[0]), int(data[1])
    rows = data[2:2 + n]
    best = 0
    prev = [0] * m
    for i in range(n):
        cur = [0] * m
        for j in range(m):
            if rows[i][j:j + 1] == b'.':
                if i > 0 and j > 0 and rows[i - 1][j:j + 1] == b'.' and rows[i][j - 1:j] == b'.':
                    cur[j] = 1 + min(prev[j], cur[j - 1], prev[j - 1])
                else:
                    cur[j] = 1
                best = max(best, cur[j] * cur[j])
        prev = cur
    sys.stdout.write(str(best) + "\n")
