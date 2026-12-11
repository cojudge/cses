import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    preorder = data[1:1 + n]
    inorder = data[1 + n:1 + 2 * n]

    # Position of each label in the inorder sequence.
    in_pos = {value: i for i, value in enumerate(inorder)}

    # Rebuild the left/right children with an explicit stack of traversal
    # segments (preorder range + inorder range). The root of a segment is
    # its first preorder value; its inorder position splits the segment
    # into the left and right subtrees. The heap-held stack means even a
    # chain-shaped tree causes no recursion-depth problems.
    left = {}
    right = {}
    stack = [(0, n - 1, 0, n - 1)]
    while stack:
        pre_l, pre_r, in_l, in_r = stack.pop()
        root = preorder[pre_l]
        left_size = in_pos[root] - in_l
        if left_size > 0:
            left[root] = preorder[pre_l + 1]
            stack.append((pre_l + 1, pre_l + left_size, in_l, in_l + left_size - 1))
        if left_size < in_r - in_l:
            right[root] = preorder[pre_l + 1 + left_size]
            stack.append((pre_l + 1 + left_size, pre_r, in_l + left_size + 1, in_r))

    # Postorder: a root-right-left preorder reversed is left-right-root.
    order = []
    stack = [preorder[0]] if n else []
    while stack:
        u = stack.pop()
        order.append(u)
        if u in left:
            stack.append(left[u])
        if u in right:
            stack.append(right[u])
    postorder = list(reversed(order))

    sys.stdout.write(' '.join(map(str, postorder)) + '\n')


main()
