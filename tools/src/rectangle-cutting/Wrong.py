a, b = map(int, input().split())
moves = 0
while a != b:
    if a < b:
        b -= a
    else:
        a -= b
    moves += 1
print(moves)
