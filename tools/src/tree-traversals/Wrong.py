import sys

# Naive attempt: the inorder traversal is printed unchanged.
data = sys.stdin.buffer.read().split()
n = int(data[0])
inorder = data[1 + n:1 + 2 * n]
sys.stdout.write(b' '.join(inorder).decode() + '\n')
