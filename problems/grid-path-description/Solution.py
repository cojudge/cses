import sys

def main():
    desc = sys.stdin.readline().strip()
    W = 9
    vis = [True] * (W * W)
    for r in range(1, 8):
        for c in range(1, 8):
            vis[r * W + c] = False
    step_of = {'U': -W, 'D': W, 'L': -1, 'R': 1}
    allowed = [frozenset(step_of.values()) if ch == '?' else frozenset([step_of[ch]]) for ch in desc]
    DIRS = (-W, W, -1, 1)
    target = 7 * W + 1
    count = 0

    def go(p, step):
        nonlocal count
        if p == target:
            if step == 48:
                count += 1
            return
        up, down, left, right = vis[p - W], vis[p + W], vis[p - 1], vis[p + 1]
        if up and down and not left and not right:
            return
        if left and right and not up and not down:
            return
        # A free neighbour (other than the target) with exactly one free
        # neighbour of its own must be entered next; two such cells, or one
        # with none, mean a dead end.
        forced = 0
        for d in DIRS:
            q = p + d
            if not vis[q] and q != target:
                free = (not vis[q - W]) + (not vis[q + W]) + (not vis[q - 1]) + (not vis[q + 1])
                if free == 0:
                    return
                if free == 1:
                    if forced:
                        return
                    forced = d
        options = (forced,) if forced else DIRS
        allow = allowed[step]
        for d in options:
            if d in allow:
                q = p + d
                if not vis[q]:
                    vis[q] = True
                    go(q, step + 1)
                    vis[q] = False

    vis[W + 1] = True
    go(W + 1, 0)
    print(count)

main()
