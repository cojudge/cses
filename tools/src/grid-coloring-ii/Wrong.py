import sys

# Plausible wrong solution: greedy row-major coloring with no
# backtracking. It always succeeds greedily here, but it declares
# IMPOSSIBLE whenever a cell gets blocked instead of searching,
# and it can also produce adjacent-equal pairs on impossible inputs
# it misjudges.
data = sys.stdin.buffer.read().split()
if data:
    n, m = int(data[0]), int(data[1])
    rows = [r.decode() for r in data[2:2 + n]]
    ans = [[''] * m for _ in range(n)]
    ok = True
    for i in range(n):
        for j in range(m):
            forbidden = rows[i][j]
            used = {forbidden}
            if i > 0:
                used.add(ans[i - 1][j])
            if j > 0:
                used.add(ans[i][j - 1])
            chosen = next((c for c in 'ABC' if c not in used), None)
            if chosen is None:
                ok = False
                break
            ans[i][j] = chosen
        if not ok:
            break
    if ok:
        sys.stdout.write('\n'.join(''.join(r) for r in ans) + "\n")
    else:
        sys.stdout.write("IMPOSSIBLE\n")
