# 872. Leaf-Similar Trees
- Difficulty: Easy
- Topic: Depth-First Search

## 1. Problem in My Own Words
- We are given two binary trees, `root1` and `root2`. We need to collect all leaf nodes (nodes with no children) from left to right for each tree and check if the two sequences are identical.

## 2. Key Idea / Pattern
Optimized: Iterative DFS with Stacks

- A left-to-right leaf sequence is produced by Depth-First Search visiting left before right. We can use two stacks and a helper function that pops from a stack until it reaches a leaf. By comparing the next leaf from each tree one by one, we can exit early on mismatch and avoid storing full leaf arrays.

## 3. Step-by-Step Approach
1, Initialize two stacks with root1 and root2 (if not None).
2, Write a helper next_leaf(stack) that pops nodes until it finds a leaf; for non-leaves, push right then left so left is processed first.
3, While either stack is non-empty, call next_leaf on both stacks and compare their values.
4, If values differ, return False immediately.
5, If the loop finishes with all leaves matching, return True.

## 4. Walkthrough on an Example
- Input: `root1 = [3,5,1,6,2,9,8,null,null,7,4]`, `root2 = [3,5,1,6,7,4,2,...]`

- Leaves of tree 1: [6, 7, 4, 9, 8].
- Leaves of tree 2: [6, 7, 4, 9, 8].
- Each leaf matches in order; both stacks empty -> return True.

## 5. Complexity
- Time: `O(n + m)`. Every node in both trees is visited at most once.
- Space: `O(h1 + h2)`. Stacks hold at most the height of each tree (O(n) worst case, O(log n) balanced).

## 6. Edge Cases
- Single node tree: root itself is a leaf, returns its value.
- Empty tree: stack is empty, contributes no leaves.
- Different tree shapes with same leaves: returns True because only leaf values matter.
- One tree has extra leaves: loop catches mismatch or non-None vs None difference and returns False.

## 7. Attempts and Mistakes
- I made a mistake in iterative DFS is pushing left before right onto the stack; since stacks are LIFO, you must push right first so left is popped first to keep left-to-right order.
