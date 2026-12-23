# 199. Binary Tree Right Side View
- Difficulty: Medium
- Topic: Breadth-First Search

## 1. Problem in My Own Words
- We are given a binary tree. We need to imagine standing on the right side of it and return the values of the nodes visible from top to bottom. This is equivalent to finding the rightmost node at every level of the tree.

## 2. Key Idea / Pattern
- Optimized: BFS (Level-Order Traversal)

- We can traverse the tree level by level using a queue. For each level, we process all nodes currently in the queue, pushing their left and right children for the next level. The last node we process at any level is guaranteed to be the rightmost node, so we record its value.

## 3. Step-by-Step Approach
1, If root is None, return an empty list.
2, Initialize a queue with root and an empty result list res.
3, While the queue is not empty, determine the number of nodes at the current level (level_size = len(queue)).
4, Loop level_size times: pop the front node, push its left and right children if they exist, and keep track of the current node.
5, After the inner loop finishes, the last processed node at this level is the rightmost node. Append its value to res. Return res.

## 4. Walkthrough on an Example
- Input: `root = [1, 2, 3, null, 5, null, 4]`

- Start: queue = [1].
- Level 0: process 1, push 2 and 3. Last node is 1. res = [1].
- Level 1: queue = [2, 3]. Process 2 (push 5), process 3 (push 4). Last node is 3. res = [1, 3].
- Level 2: queue = [5, 4]. Neither has children. Last node is 4. res = [1, 3, 4].
- Queue is empty. Return [1, 3, 4].

## 5. Complexity
- Time: O(n). Every node in the tree is added to and popped from the queue exactly once.
- Space: O(w). The queue holds at most the maximum width w of the tree (in the worst case for a full binary tree, w ≈ n/2, which is O(n)).

## 6. Edge Cases
- Empty tree: root is None, immediately returns `[]`.
- Single node: queue has one node, processes it, appends its value, returns `[root.val]`.
- Skewed tree(left or right): queue size is always 1, processes one node per level, returns all nodes on that path.
- Tree with varying depths: levels with fewer nodes still correctly pick their single/rightmost node.

## 7. Attempts and Mistakes
- When I first looked at this problem, I wrote a BFS that stored an entire list of values for every level and then took `level[-1]` at the end. While this works in `O(n)` time, it wastes memory storing nodes we don't need. To optimize, I simply track the last node popped during the level loop instead of storing the whole level. Another common mistake is using queue.pop(0) on a standard Python list, which is `O(n)` per pop and can cause a Time Limit Exceeded error on wide trees; using a deque or an index-based approach avoids this `O(n²)` slowdown.
