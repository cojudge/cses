n = int(input())
x = list(map(int, input().split()))
reach = {0}
for c in x:
    reach |= {s + c for s in reach}
res = sorted(reach)  # forgets to drop the empty sum 0
print(len(res))
print(*res)
