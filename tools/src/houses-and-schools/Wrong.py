import sys

# Naive attempt: schools are placed in the first k houses.
data = list(map(int, sys.stdin.buffer.read().split()))
n, k = data[0], data[1]
children = data[2:2 + n]
last_school = k - 1  # 0-based index of the rightmost school
total = 0
for i, c in enumerate(children):
    distance = 0 if i <= last_school else i - last_school
    total += c * distance
sys.stdout.write(str(total) + '\n')
