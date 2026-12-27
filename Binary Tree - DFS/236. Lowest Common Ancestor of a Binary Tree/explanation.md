# 236. Lowest Common Ancestor of a Binary Tree
- Difficulty: Medium
- Topic: Depth-First Search

## 1. Problem in My Own Words
- We are given a binary tree and two nodes p and q. We need to find the lowest node in the tree that has both p and q as descendants (where a node can be a descendant of itself).

## 2. Key Idea / Pattern
Optimized: Recursive Post-Order DFS

- If we traverse down the tree, whenever we hit p or q we return that node. At any node, if both left and right recursive calls return non-null results, it means p and q are split across the two subtrees, making the current node the LCA. Otherwise, we propagate the non-null result upward.

## 3. Step-by-Step Approach
1, If root is None, or root is p, or root is q, return root.
2, Recursively call on root.left and root.right to get left and right results.
3, If both left and right are non-None, return root (this is the split point / LCA).
4, Otherwise, return left if it exists, else return right.

## 4. Walkthrough on an Example
- Input: `root = [3, 5, 1]`, `p = 5`, `q = 1`

- At 3: not p or q. Recurse left (5) -> returns 5. Recurse right (1) -> returns 1.
- Both left (5) and right (1) are non-None -> return root 3.

**5. Complexity**
- Time: `O(n)`. Every node is visited at most once in the worst case.
- Space: `O(h)`. Recursion stack holds at most the height of the tree (O(n) skewed, O(log n) balanced).

## 6. Edge Cases
- p is ancestor of q (or vice versa): returns p (or q) as soon as it's encountered, because a node can be a descendant of itself.
- p and q are the root: returns root immediately.
- p and q are in the same subtree: only one side returns non-None at each ancestor, propagating upward until the true LCA is reached.

## 7. Attempts and Mistakes
- I made a mistake that i forgot the base case where `root == p` or `root == q`; without it, you'd keep searching unnecessarily or miss the case where one node is an ancestor of the other.
