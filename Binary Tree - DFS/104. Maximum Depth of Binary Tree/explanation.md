# 104. Maximum Depth of Binary Tree
- Difficulty: Easy
- Topic: Tree, Depth-First Search

## 1. Problem in My Own Words
- We are given the root of a binary tree. We need to find the maximum depth, which is the number of nodes along the longest path from the root down to the farthest leaf.

**2. Key Idea / Pattern**
Optimized: Recursion(Depth-First Search)

- A binary tree is made of smaller subtrees. The maximum depth of any node is 1(for the node itself) plus the larger of the maximum depths of its left and right children. If the node is None, its depth is 0.

## 3. Step-by-Step Approach
1, Check if the current node is None. If it is, return 0.
2, Recursively find the maximum depth of the left subtree.
3, Recursively find the maximum depth of the right subtree.
4, Take the larger of the two depths and add 1 (for the current node).
5, Return that result.

## 4. Walkthrough on an Example
- Input: `root = [3, 9, 20, null, null, 15, 7]`

- Node 9 has no children: returns 1 + max(0, 0) = 1.
- Node 15 and 7 have no children: each returns 1.
- Node 20 has left 15 (1) and right 7 (1): returns 1 + max(1, 1) = 2.
- Node 3 has left 9 (1) and right 20 (2): returns 1 + max(1, 2) = 3.

- Return 3.

## 5. Complexity
- Time: `O(n)`. We visit every node in the tree exactly once.
- Space: `O(h)`. The recursion stack takes space proportional to the height of the tree. In the worst case (skewed tree), this is O(n); in a balanced tree, it is O(log n).

## 6. Edge Cases
- Empty tree: root = None, returns 0 immediately.
- Only root node: [1], returns 1.
- Skewed tree (all left or all right children): recursion goes deep, returns the exact count of nodes in the chain.

## 7. Attempts and Mistakes
- When I first looked at this problem, I thought about using a queue to traverse the tree level by level(BFS), which works in O(n) time but uses `O(n)` extra space and requires a lot of boilerplate code. 
