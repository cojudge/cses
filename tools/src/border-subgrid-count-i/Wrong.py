import sys

# Plausible wrong solution: it counts filled monochromatic squares
# (every cell of the square equal) instead of squares whose border
# alone is monochromatic.
data = sys.stdin.buffer.read().split()
if data:
    n, k = int(data[0]), int(data[1])
    rows = data[2:2 + n]
    answer = [0] * k
    prev = [0] * n
    for i in range(n):
        cur = [0] * n
        row = rows[i]
        prev_row = rows[i - 1] if i else b''
        for j in range(n):
            c = row[j] - 65
            v = 1
            if i > 0 and j > 0 and prev_row[j] == row[j] and row[j - 1] == row[j] and prev_row[j - 1] == row[j]:
                v = 1 + min(prev[j], cur[j - 1], prev[j - 1])
            cur[j] = v
            answer[c] += v
        prev = cur
    sys.stdout.write("\n".join(map(str, answer)) + "\n")
