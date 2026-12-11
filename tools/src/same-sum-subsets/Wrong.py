import sys

# Plausible wrong solution: it looks for a single element equal to
# the sum of some others via subset-sum DP over the total sum
# (infeasible for large sums, and it misses solutions whose equal
# subsets both have several elements not aligned this way when the
# DP table is capped).
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    xs = [int(v) for v in data[1:1 + n]]
    total = sum(xs)
    if total > 200000:
        sys.stdout.write("IMPOSSIBLE\n")
    else:
        reach = {0}
        parent = {}
        found = None
        s = set(xs)
        for v in xs:
            for cur in list(reach):
                nv = cur + v
                if nv in s and nv != v:
                    found = (nv, v)
                    break
                reach.add(nv)
            if found:
                break
        if found:
            large, single = found
            sys.stdout.write(f"1\n{single}\n1\n{large}\n")
        else:
            sys.stdout.write("IMPOSSIBLE\n")
