## Approach

Rebuild the tree's left and right children from the two traversals, then read off the postorder iteratively. A segment is described by its preorder and inorder ranges: its root is the first preorder value, and the root's inorder position splits the segment into the left subtree (everything before the root in inorder) and the right subtree (everything after it). Processing these segments with an explicit stack (held on the heap, so a chain-shaped tree is safe) links every node to its children in linear time, using a position map for the inorder sequence. Finally, a root-right-left preorder of the rebuilt tree, reversed, is exactly the left-right-root postorder.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)
