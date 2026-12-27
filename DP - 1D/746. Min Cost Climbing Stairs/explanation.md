# 746. Min Cost Climbing Stairs
- Difficulty: Easy
- Topic: Array, Dynamic Programming

## 1. Problem in My Own Words**
We are given an array cost where cost[i] is the cost of step i. From each step we can climb 1 or 2 steps, and we can start from step 0 or step 1. We need to find the minimum total cost to reach the top (past the last step).

## 2. Key Idea / Pattern
Optimized: Dynamic Programming (Space-Optimized)

The minimum cost to arrive at step i is cost[i] + min(cost to arrive at i-1, cost to arrive at i-2). Because each state only depends on the previous two states, we don't need an array—just two rolling variables.

## 3. Step-by-Step Approach
1, Initialize `prev2 = cost[0]` and `prev1 = cost[1]`.
2, Loop i from 2 to len(cost) - 1.
3, Calculate `curr = cost[i] + min(prev1, prev2)`.
4, Shift prev2 = prev1 and prev1 = curr.
5, After the loop, return min(prev1, prev2) because the top can be reached from either the last step or the second-to-last step.

## 4. Walkthrough on an Example
- Input: `cost = [10, 15, 20]`

- prev2 = 10, prev1 = 15.
- i=2 (20): curr = 20 + min(15, 10) = 30. prev2 = 15, prev1 = 30.
- Return min(30, 15) = 15.

## 5. Complexity
- Time: `O(n)`. Single pass through cost from index 2 to n-1.
- Space: `O(1)`. Only three integer variables are used.

**6. Edge Cases**
- Length 2: [10, 15] -> loop doesn't run, returns min(10, 15) = 10.
- Length 3: [1, 100, 1] -> can start at 0, step on 1, jump 2 to top -> cost 1, or start at 1 -> 100; returns 1.
- Large costs: standard integer addition handles it without overflow in Python.

## 7. Attempts and Mistakes
- When I first looked at this problem, my instinct was plain recursion trying both +1 and +2 jumps from each step, which took O(2^n) time and caused a Time Limit Exceeded error. Another approach used a DP array of size n, which worked in `O(n)` time but took `O(n)` space. To optimize space, I kept only the last two DP values in variables.
