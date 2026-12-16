# 700. Search in a Binary Search Tree
- Difficulty: Easy
- Topic: Binary Search Tree

## 1. Problem in My Own Words
- We are given the root of a Binary Search Tree, `root` and a target value, `val`. We need to find the node with that value and return its subtree. If not found, return `None`.

## 2. Key Idea / Pattern
Optimized: BST Property (Binary Search)

- In a BST, all values in the left subtree are smaller than the parent, and all values in the right subtree are larger. So at each node, we compare the target with the current value and go either left or right, discarding the other half completely.

## 3. Step-by-Step Approach
1, Start at the root node.
2, While the current node is not None:
3, If the current node's value equals the target, return the current node.
4, If the target is smaller than the current node's value, move to the left child.
5, If the target is larger, move to the right child. If we reach None without finding it, return None.

## 4. Walkthrough on an Example
- Input: `root = [4, 2, 7, 1, 3]`, `val = 2`

- Start at 4. Target 2 < 4, go left to 2.
- At 2. Target 2 == 2. Found! Return node 2 (which includes its children 1 and 3).

## 5. Complexity**
- Time: `O(h)`. We only traverse down one path of the tree, where h is the height. In a balanced BST, this is O(log n); in the worst case (skewed), O(n).
- Space: `O(1)` for the iterative version; O(h) for the recursive version due to the call stack.

## 6. Edge Cases
- Empty tree: root = None, loop doesn't run, returns None.
- Target not in tree: goes down to a leaf's None child, returns None.
- Target is the root: returns root immediately on the first check.
- Target at a leaf: traverses down the path and returns the leaf node.

## 7. Attempts and Mistakes
- I made a common mistake is flipping the comparison signs(going right when val < root.val).
- Another mistake is returning just the node's value instead of the node itself(and its subtree).
