# 198. House Robber
- Difficulty: Medium
- Topic: Array, Dynamic Programming

## 1. Problem in My Own Words
We are given an array of non-negative integers representing money in houses along a street. We cannot rob two adjacent houses on the same night. We need to find the maximum amount of money we can rob.

## 2. Key Idea / Pattern
Optimized: Dynamic Programming (Space-Optimized)

- For each house, we either rob it (which means we must add its value to the best total from two houses ago) or skip it (keeping the best total from the previous house). Since we only need the last two states, we can track them with two rolling variables.

## 3. Step-by-Step Approach
1, Initialize prev2 = 0 and prev1 = 0 (representing best for i-2 and i-1).
2, Loop through each num in nums.
3, Compute curr = max(prev1, prev2 + num).
4, Shift prev2 = prev1 and prev1 = curr.
5, After the loop, return prev1.

## 4. Walkthrough on an Example
- `Input: nums = [1, 2, 3, 1]`

- num=1: curr = max(0, 0+1) = 1. prev2=0, prev1=1.
- num=2: curr = max(1, 0+2) = 2. prev2=1, prev1=2.
- num=3: curr = max(2, 1+3) = 4. prev2=2, prev1=4.
- num=1: curr = max(4, 2+1) = 4. prev2=4, prev1=4.
- Return 4.

## 5. Complexity
- Time: `O(n)`. Single pass through the array.
- Space: `O(1)`. Only two integer variables are used.

## 6. Edge Cases
- Single house: [5] -> returns 5.
- Two houses: [2, 3] -> returns max(2, 3) = 3.
- All zeros: [0, 0, 0] -> returns 0.
- Alternating high values: [100, 1, 1, 100] -> returns 200.

## 7. Attempts and Mistakes
- When I first looked at this problem, my instinct was to write plain recursion trying both rob and skip choices at each house, which took `O(2^n)` time and caused a Time Limit Exceeded error.
