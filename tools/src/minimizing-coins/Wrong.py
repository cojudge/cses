n, x = map(int, input().split())
c = sorted(map(int, input().split()), reverse=True)
cnt = 0
for v in c:
    cnt += x // v
    x %= v
print(cnt if x == 0 else -1)
