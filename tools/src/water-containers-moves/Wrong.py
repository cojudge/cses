import sys
from collections import deque

# Plausible wrong solution: BFS minimizing the NUMBER of moves
# instead of the total amount of moved water.
data = sys.stdin.buffer.read().split()
if len(data) >= 3:
    a, b, x = int(data[0]), int(data[1]), int(data[2])
    dist = {(0, 0): 0}
    parent = {}
    q = deque([(0, 0)])
    goal = None
    while q:
        ca, cb = q.popleft()
        if ca == x:
            goal = (ca, cb)
            break
        nxt = [
            (a, cb, "FILL A"), (ca, b, "FILL B"),
            (0, cb, "EMPTY A"), (ca, 0, "EMPTY B"),
        ]
        pour = min(ca, b - cb)
        if pour > 0:
            nxt.append((ca - pour, cb + pour, "MOVE A B"))
        pour = min(cb, a - ca)
        if pour > 0:
            nxt.append((ca + pour, cb - pour, "MOVE B A"))
        for na, nb, mv in nxt:
            if (na, nb) not in dist:
                dist[(na, nb)] = dist[(ca, cb)] + 1
                parent[(na, nb)] = ((ca, cb), mv)
                q.append((na, nb))
    if goal is None:
        print(-1)
    else:
        moves = []
        cur = goal
        total = 0
        # Re-simulate to get the transferred-water total.
        state = (0, 0)
        seq = []
        while cur != (0, 0):
            prev, mv = parent[cur]
            seq.append(mv)
            cur = prev
        seq.reverse()
        ca, cb = 0, 0
        for mv in seq:
            if mv == "FILL A":
                total += a - ca; ca = a
            elif mv == "FILL B":
                total += b - cb; cb = b
            elif mv == "EMPTY A":
                total += ca; ca = 0
            elif mv == "EMPTY B":
                total += cb; cb = 0
            elif mv == "MOVE A B":
                p = min(ca, b - cb); total += p; ca -= p; cb += p
            else:
                p = min(cb, a - ca); total += p; cb -= p; ca += p
        print(len(seq), total)
        for mv in seq:
            print(mv)
