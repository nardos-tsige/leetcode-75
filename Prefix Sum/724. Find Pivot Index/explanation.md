# 724. Find Pivot Index
- Difficulty: Easy
- Topic: Prefix Sum

## 1. Problem in My Own Words
We are given an array. We need to find an index where the sum of numbers to its left equals the sum of numbers to its right. The pivot element itself is excluded from both sums. If the pivot is at the very start or end, the missing side counts as 0. Return the leftmost such index, or -1 if none exists.

## 2. Key Idea / Pattern
**Optimized: **Prefix Sum

- Instead of summing the left and right sides from scratch for every index(which is `O(n²)`), we first find the total sum of the array. Then we scan left to right while keeping track of the left sum. The right sum can be found in `O(1)` using the formula: `right_sum = total_sum - left_sum - nums[i]`.

## 3. Step-by-Step Approach
1, Calculate the total sum of the entire array.
2, Initialize `left_sum = 0`.
3, Loop through the array with index i and value num.
4, Calculate `right_sum = total_sum - left_sum - num`.
5, If `left_sum == right_sum`, return i immediately. Otherwise, add num to left_sum and continue. If the loop finishes without finding a match, return -1.

## 4. Walkthrough on an Example
-**Input: **`nums = [1, 7, 3, 6, 5, 6]`

- total_sum = 28, left_sum = 0.
- i = 0 (num 1): right_sum = 28 - 0 - 1 = 27. Not equal. left_sum = 1.
- i = 1 (num 7): right_sum = 28 - 1 - 7 = 20. Not equal. left_sum = 8.
- i = 2 (num 3): right_sum = 28 - 8 - 3 = 17. Not equal. left_sum = 11.
- i = 3 (num 6): right_sum = 28 - 11 - 6 = 11. Equal! Return 3.

## 5. Complexity
- **Time: **`O(n)`. Two linear passes: one to sum the array, one to find the pivot.
- **Space: **`O(1)`. We only store two integer variables (`total_sum` and `left_sum`).

## 6. Edge Cases
- Pivot at index 0: [2, 1, -1], total = 2, left_sum = 0, right_sum = 2 - 0 - 2 = 0. Returns 0.
- Pivot at last index: [1, 2, 3], at i=2, left_sum = 3, right_sum = 0? Wait, left_sum=1+2=3, right_sum=0, not equal. For [-1, -1, 2, 0]: at i=3, left_sum=0, right_sum=0, returns 3.
- No pivot exists: [1, 2, 3], returns -1.
- Negative numbers: handled naturally by addition/subtraction.

## 7. Attempts and Mistakes
- When I first looked at this problem, my instinct was to use nested loops to sum the left and right sides for every single index. This works, but it takes `O(n²)` time and causes a Time Limit Exceeded error on large arrays. I attached the code of my brute-force solution, though.
