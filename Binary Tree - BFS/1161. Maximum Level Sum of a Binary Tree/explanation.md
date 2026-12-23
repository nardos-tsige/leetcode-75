# 1161. Maximum Level Sum of a Binary Tree
- Difficulty: Medium
- Topic: Breadth-First Search

## 1. Problem in My Own Words
- We are given a binary tree with root at level 1. We need to calculate the sum of node values at each level and return the smallest level number that has the maximum sum.

## 2. Key Idea / Pattern
Optimized: BFS (Level-Order Traversal)
- To compute sums level by level naturally, we use Breadth-First Search with a queue. At each iteration, we process all nodes currently in the queue (which belong to the same level), sum their values, push their children for the next level, and compare the sum against the maximum seen so far.

## 3. Step-by-Step Approach
1, Initialize queue with root, level = 1, max_sum = -infinity, and best_level = 1.
2, While queue is not empty, loop through all nodes currently in the queue.
3, Add each node's value to curr_sum and collect its left and right children into next_level.
4, After finishing the level, if curr_sum > max_sum, update max_sum and best_level.
5, Replace queue with next_level, increment level by 1, and repeat. Return best_level.

## 4. Walkthrough on an Example
- Input: `root = [1, 7, 0, 7, -8]`
- Level 1: sum = 1 -> max_sum = 1, best_level = 1.
- Level 2: sum = 7 + 0 = 7 -> 7 > 1, max_sum = 7, best_level = 2.
-  Level 3: sum = 7 + (-8) = -1 -> not > 7.
- Queue empty. Return 2.

## 5. Complexity
- Time: `O(n)`. Every node is visited exactly once during BFS.
- Space: `O(w)`. The queue holds at most the maximum width w of the tree (up to `O(n)` for a full level).

## 6. Edge Cases
- Single node: only level 1 exists, returns 1.
- Negative values at all levels: initializing max_sum to -infinity ensures negative sums are handled properly.
- Tie between levels: strict `>` comparison keeps the smaller (earlier) level as required.
- Left-skewed or right-skewed tree: width is 1, queue never exceeds size 1.

## 7. Attempts and Mistakes
- I made a common mistake is initializing `max_sum` to 0; if a tree has only negative values, 0 would beat all level sums and the code would wrongly return level 1 without updating. Initializing to -infinity solves this.
