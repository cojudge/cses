import sys

# Naive attempt: always combine the two largest remaining numbers,
# which generally does not reach zero even when a solution exists... (it
# also claims -1 whenever it fails, even if a sequence exists).
data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
arr = list(data[1:1 + n])
ops = []
while len(arr) > 1:
    arr.sort()
    b = arr.pop()
    a = arr.pop()
    ops.append(f'{a} {b}')
    arr.append(abs(a - b))
if arr and arr[0] == 0:
    sys.stdout.write('\n'.join(ops) + ('\n' if ops else ''))
else:
    sys.stdout.write('-1\n')
