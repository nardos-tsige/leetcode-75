# 1448. Count Good Nodes in Binary Tree
- Difficulty: Medium
- Topic: Binary Tree
## 1. Problem in My Own Words
- We are given a binary tree. A node is "good" if no node on the path from the root to that node has a value greater than it. We need to return the total number of good nodes.

## 2. Key Idea / Pattern
Optimized: DFS (Pre-order Traversal) tracking maximum

- Instead of storing the whole path and finding the maximum every time, we can pass the maximum value seen so far down the recursion. A node is good if its value is greater than or equal to this running maximum.

## 3. Step-by-Step Approach
1, Start DFS from the root with an initial max_val of negative infinity (float('-inf')).
2, If the current node is None, return 0.
3, Check if node.val >= max_val. If so, count = 1 (good node), else count = 0.
4, Update max_val = max(max_val, node.val).
5, Recursively sum the counts from the left and right subtrees: count + dfs(left) + dfs(right).

## 4. Walkthrough on an Example
- Input: `[3, 1, 4, 3, null, 1, 5]`
- At 3 (max -inf): 3 >= -inf -> good (+1), max becomes 3.
- At 1 (max 3): 1 >= 3 False (+0), max stays 3.
- At 3 (max 3): 3 >= 3 True (+1), max becomes 3.
- At 4 (max 3): 4 >= 3 True (+1), max becomes 4.
- At 1 (max 4): 1 >= 4 False (+0).
- At 5 (max 4): 5 >= 4 True (+1).
- Total = 4.

## 5. Complexity
- Time: `O(n)`. 
- Space: `O(h)`. 

## 6. Edge Cases
- Single node: root is always good, returns 1.
- All decreasing values down a path: only root is good, returns 1.
- Duplicate values along path: using >= ensures a node equal to the max is still considered good.
- Negative values: initializing max_val to float('-inf') correctly handles negative node values.

## 7. Attempts and Mistakes
- I made a mistake using `>` instead of `>=` when checking if a node is good; the problem says "no nodes with a value strictly greater", so equal values are allowed and must use `>=`.
