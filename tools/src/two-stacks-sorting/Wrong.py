import sys

# Plausible wrong solution: greedy simulation that always puts the
# next element on the eligible stack with the smallest top. This
# gets stuck on solvable instances such as 5 2 4 1 6 3.
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    perm = [int(v) for v in data[1:1 + n]]
    stacks = [[], []]
    choice = []
    idx = 0
    need = 1
    ok = True
    while need <= n:
        popped = False
        for s in (0, 1):
            if stacks[s] and stacks[s][-1] == need:
                stacks[s].pop()
                need += 1
                popped = True
                break
        if popped:
            continue
        if idx >= n:
            ok = False
            break
        v = perm[idx]
        elig = [s for s in (0, 1) if not stacks[s] or stacks[s][-1] > v]
        if not elig:
            ok = False
            break
        s = min(elig, key=lambda s: stacks[s][-1] if stacks[s] else 10 ** 9)
        stacks[s].append(v)
        choice.append(str(s + 1))
        idx += 1
    if ok and idx >= n:
        sys.stdout.write(' '.join(choice) + "\n")
    else:
        sys.stdout.write("IMPOSSIBLE\n")
