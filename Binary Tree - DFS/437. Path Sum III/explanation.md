# 437. Path Sum III
- Difficulty: Medium
- Topic: Depth-First Search

## 1. Problem in My Own Words
- We are given a binary tree, `root` and a `targetSum`. We need to count the number of downward paths (parent to child) whose node values sum to targetSum. The path can start and end at any node.

## 2. Key Idea / Pattern
Optimized: Prefix Sum + Hash Map (DFS)

- As we traverse down a path, we keep a running prefix sum and a dictionary that records how many times each prefix sum has appeared on the current path. For a path ending at the current node to sum to targetSum, there must be an earlier prefix sum equal to (`curr_sum - targetSum`). We look that up in `O(1)` time.

## 3. Step-by-Step Approach
1, Initialize a dictionary prefix_counts with {0: 1} (representing the empty prefix before root).
2, Perform DFS, passing down curr_sum (initialized to 0).
3, At each node, add node.val to curr_sum.
4, Look up curr_sum - targetSum in prefix_counts and add it to the count.
5, Add curr_sum to prefix_counts, recurse on left and right children, then remove curr_sum from prefix_counts before returning (backtracking).

## 4. Walkthrough on an Example
- Input: `root = `[10, 5, -3, 3, 2, null, 11]`, `targetSum = 8`

- prefix_counts = {0: 1}.
- At 10: curr = 10, need 2 -> 0 matches. Map: {0:1, 10:1}.
- At 5: curr = 15, need 7 -> 0 matches.
- At 3: curr = 18, need 10 -> 1 match (10->5->3).
- Backtrack to 5, go right to 2 then 1: curr = 18, need 10 -> 1 match (10->5->2->1).
- Backtrack to 10, go right to -3 then 11: curr = 18, need 10 -> 1 match (10->-3->11).
- Total = 3.

## 5. Complexity
- Time: O(n). Each node is visited once, and dictionary operations are O(1).
- Space: O(h). The recursion stack and dictionary store at most the height of the tree.

## 6. Edge Cases
- Empty tree: returns 0.
- Single node equal to targetSum: returns 1.
- Single node not equal: returns 0.
- Negative values and zero: prefix sum dictionary handles duplicates and negative sums properly.
- Paths starting at non-root nodes: handled because we look up curr_sum - targetSum against all earlier prefixes on the path.

## 7. Attempts and Mistakes
- When I first looked at this problem, my instinct was to run a new DFS from every node to check all paths starting there, which takes `O(n²)` time. I attached the brute-force solution to this folder, if you're interested in checking in. But to fix this, I used the prefix sum + hash map technique to solve it in a single `O(n)` pass. A common mistake is forgetting to decrement/remove the prefix sum from the dictionary during backtracking after finishing a subtree, which pollutes the counts for sibling branches.
