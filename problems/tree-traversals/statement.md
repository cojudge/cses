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
