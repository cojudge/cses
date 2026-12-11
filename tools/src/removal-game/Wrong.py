n = int(input())
x = list(map(int, input().split()))
l, r = 0, n - 1
score = 0
turn = 0
while l <= r:
    if x[l] >= x[r]:
        v = x[l]; l += 1
    else:
        v = x[r]; r -= 1
    if turn == 0:
        score += v
    turn ^= 1
print(score)
