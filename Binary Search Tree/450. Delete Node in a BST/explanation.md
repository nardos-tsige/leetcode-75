# 450. Delete Node in a BST
- Difficulty: Medium
- Topic: Binary Search Tree

## 1. Problem in My Own Words
- We are given a Binary Search Tree, `root` and a key, `key`. We need to remove the node with that key and return the new root of the BST. If the key doesn't exist, return the tree unchanged.

## 2. Key Idea / Pattern
Optimized: Recursive BST Search + Inorder Successor

- Use the BST property to search for the key in O(H) time. Once found, handle the three deletion cases: no child, one child(replace with the child), or two children (replace node value with its inorder successor—the minimum node in the right subtree—and delete that successor recursively).

## 3. Step-by-Step Approach
1, If root is None, return None.
2, If key < root.val, recursively delete in root.left and assign back to root.left.
3, If key > root.val, recursively delete in root.right and assign back to root.right.
4, If key == root.val: if no left child, return root.right; if no right child, return root.left.
5, If both children exist, find the leftmost node in root.right (inorder successor), copy its value to root.val, and recursively delete that successor value from root.right. Return root.

## 4. Walkthrough on an Example
- Input: `root = [5, 3, 6, 2, 4, null, 7], key = 3`

- At 5: key 3 < 5 -> go left.
- At 3: found! Has left (2) and right (4).
- Leftmost in right subtree is 4. Set node 3's value to 4.
- Delete 4 from the right subtree (returns None). Node 4 now has left child 2.
- Return root 5.

## 5. Complexity
- Time: `O(h)`. We follow one root-to-leaf path, where h is the tree height (`O(log n)` average, `O(n)` worst case).
- Space: `O(h)`. Recursion call stack takes `O(h)` space.

## 6. Edge Cases
- Key not in tree: recursion reaches None, returns tree unchanged.
- Deleting the root: works for 0, 1, or 2 children.
- Leaf node deletion: returns None for that branch.
- Skewed tree: time and space become `O(n)`, still handles it correctly.

## 7. Attempts and Mistakes
- I made a common mistake when replacing a node with two children is trying to swap node objects directly instead of copying the successor's value and deleting the successor from the right subtree.
- Another mistake is forgetting to return the updated root pointer back up the recursion chain.
