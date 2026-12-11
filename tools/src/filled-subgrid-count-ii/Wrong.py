import sys

# Plausible wrong solution: it counts only height-1 rectangles, by
# summing each cell's horizontal run of equal letters in its row.
data = sys.stdin.buffer.read().split()
if data:
    n, k = int(data[0]), int(data[1])
    rows = data[2:2 + n]
    answer = [0] * k
    for i in range(n):
        run = 0
        prev = None
        for ch in rows[i]:
            run = run + 1 if ch == prev else 1
            prev = ch
            answer[ch - 65] += run
    sys.stdout.write("\n".join(map(str, answer)) + "\n")
