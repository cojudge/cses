import sys

# Plausible wrong solution: for each cell it counts maximal
# rectangles ending there and only records the maximal size,
# missing all smaller sub-rectangles.
data = sys.stdin.buffer.read().split()
if data:
    n, m = int(data[0]), int(data[1])
    rows = [r.decode() for r in data[2:2 + n]]
    heights = [0] * m
    ans = [[0] * m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            heights[j] = 0 if rows[i][j] == '*' else heights[j] + 1
            # maximal width at this height ending at column j
            w = 0
            for jj in range(j, -1, -1):
                if heights[jj] >= heights[j]:
                    w += 1
                else:
                    break
            ans[i][j] = max(ans[i][j], heights[j] * w)
    sys.stdout.write('\n'.join(' '.join(map(str, r)) for r in ans) + "\n")
