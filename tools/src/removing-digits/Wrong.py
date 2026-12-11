n = int(input())
steps = 0
while n > 0:
    n -= min(int(c) for c in str(n) if c != '0')
    steps += 1
print(steps)
