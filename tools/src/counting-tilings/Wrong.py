import sys
n, m = map(int, sys.stdin.read().split())
# only counts tilings made of full vertical/horizontal strips (wrong)
print((1 if n % 2 == 0 else 0) + (1 if m % 2 == 0 else 0))
