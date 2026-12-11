DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
A binary tree has `n` nodes with distinct labels `1, ..., n`. Its *preorder* traversal visits the root, then the left subtree, then the right subtree; its *inorder* traversal visits the left subtree, then the root, then the right subtree; its *postorder* traversal visits the left subtree, then the right subtree, then the root.

You are given the preorder and inorder traversals of a binary tree. Determine its postorder traversal.

**Input**

- The first line contains `n`.
- The second line contains the preorder traversal.
- The third line contains the inorder traversal.

You may assume the input corresponds to a binary tree.

**Output**

Print the postorder traversal as `n` integers separated by spaces.

**Constraints:**

- 1 ≤ n ≤ 10^5
'''

HINTS = ['The root of a segment is its first preorder value; its position in the inorder sequence splits the segment into left and right subtrees.',
         'Process segments with an explicit stack to link children, then read the postorder from the rebuilt tree iteratively.']

SAMPLES = [('5\n5 3 2 1 4\n3 5 1 2 4\n', '3 1 4 2 5\n')]


def gen(rng):
    def fmt(preorder, inorder):
        return f'{len(preorder)}\n' + ' '.join(map(str, preorder)) + '\n' + ' '.join(map(str, inorder)) + '\n'

    def traversals_from_children(left, right, root):
        preorder = []
        stack = [root]
        while stack:
            u = stack.pop()
            preorder.append(u)
            if right[u] != 0:
                stack.append(right[u])
            if left[u] != 0:
                stack.append(left[u])
        inorder = []
        stack = []
        u = root
        while stack or u != 0:
            while u != 0:
                stack.append(u)
                u = left[u]
            u = stack.pop()
            inorder.append(u)
            u = right[u]
        return preorder, inorder

    def balanced(n):
        left = [0] * (n + 1)
        right = [0] * (n + 1)
        for i in range(1, n + 1):
            if 2 * i <= n:
                left[i] = 2 * i
            if 2 * i + 1 <= n:
                right[i] = 2 * i + 1
        return traversals_from_children(left, right, 1)

    def random_bst(n):
        values = list(range(1, n + 1))
        rng.shuffle(values)
        left = [0] * (n + 1)
        right = [0] * (n + 1)
        root = values[0]
        for v in values[1:]:
            u = root
            while True:
                if v < u:
                    if left[u] == 0:
                        left[u] = v
                        break
                    u = left[u]
                else:
                    if right[u] == 0:
                        right[u] = v
                        break
                    u = right[u]
        return traversals_from_children(left, right, root)

    left_chain_pre = list(range(1, 11))
    left_chain_in = list(range(10, 0, -1))
    right_chain = list(range(1, 11))

    return [
        fmt([1], [1]),
        fmt(left_chain_pre, left_chain_in),
        fmt(right_chain, right_chain),
        fmt(*random_bst(1000)),
        fmt(list(range(1, 100001)), list(range(100000, 0, -1))),
    ]
