import sys
# uses floor instead of ceiling for the quarter-turn cycles (wrong for odd n)
M = 10**9 + 7; n = int(sys.stdin.read()); c = n * n
print((pow(2, c, M) + pow(2, (c + 1) // 2, M) + 2 * pow(2, c // 4, M)) * pow(4, M - 2, M) % M)
