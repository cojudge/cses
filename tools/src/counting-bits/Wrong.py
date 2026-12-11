import sys
n = int(sys.stdin.read().split()[0])
# Brute force: far too slow for large n.
print(sum(bin(i).count('1') for i in range(1, n + 1)))
