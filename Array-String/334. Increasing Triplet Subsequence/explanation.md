# 334. Increasing Triplet Subsequence
- Difficulty: Medium
- Topic: Array, Greedy

## 1. Problem in My Own Words
- We are given an array of integers,`nums`. We need to figure out if there are three numbers in the array that are strictly increasing, and they have to appear in the same order as they do in the array(so the index of the first is less than the second, which is less than the third). If we find even one such triplet, we return `True`. If not, we return `False`.

## 2. Key Idea / Pattern
**Optimized:** Greedy Tracking

- Instead of checking every combination, we can scan the array just once while keeping track of the two smallest numbers we've seen so far that can form the start of our triplet. Let's call them `first` and `second`. As we look through the numbers, if we find a number larger than `second`, it means we've successfully found all three numbers, so we can immediately return true.

## 3. Step-by-Step Approach
1, Initialize two variables, `first` and `second`, to infinity (so any number in the array will be smaller initially).
2, Loop through each number in the array.
3, If the current number is less than or equal to `first`, we update `first` to be this new, smaller number.
4, Otherwise, if the current number is less than or equal to `second`, we update `second` to be this number (which means we found a valid second step for our triplet).
5, If the number is bigger than both `first` and `second`, we've found our third number, so we instantly return true. If the loop finishes without returning, we return false.

## 4. Walkthrough on an Example
- **Input:** `nums = [2, 1, 3, 4]`

- Initialize: `first = infinity`, `second = infinity`.

Loop 1: Current number is `2`. It's smaller than `first`, so `first = 2`.
Loop 2: Current number is `1`. It's smaller than `first`, so `first = 1`. (Notice how 2 is replaced, because 1 is a much better starting point for building a sequence).
Loop 3: Current number is `3`. It's bigger than `first` (1) but smaller than `second`, so `second = 3`.
Loop 4: Current number is `4`. It's bigger than `first` (1) and also bigger than `second` (3). We found our triplet! Return `True`.

## 5. Complexity
- **Time: **`O(n)`. We only iterate through the array exactly one time.
- **Space:** `O(1)`. We only store two integer variables (`first` and `second`), regardless of how big the array is.

## 6. Edge Cases
- Array length less than 3: `[1, 2]`, the loop finishes quickly, and we return false because it's impossible to form a triplet.
- All decreasing numbers: `[5, 4, 3, 2, 1]`, `first` keeps updating to the smallest number, but we never find a valid `second`, so it returns false.
- Duplicate numbers: `[1, 1, 1, 1]`, using the `<=` condition ensures duplicates don't incorrectly trigger a sequence, and it returns false.
- Triplet at the very end: `[10, 20, 5, 6, 7]`, it successfully updates `first` to 5, `second` to 6, then finds 7 at the end.

## 7. Attempts and Mistakes
- When I first looked at this problem, my immediate instinct was to try every single combination linearly using a brute-force approach. I wrote a solution with three nested loops to check every possible index `i`, `j`, and `k` to see if `nums[i] < nums[j] < nums[k]`. While this works logically, it resulted in an O(n³) time complexity, which is terribly slow and causes a Time Limit Exceeded error on large arrays. But, I attached the brute-force code, though.
- Another mistake I made was trying to sort the array first; but sorting destroys the original index order, which is required by the problem. To fix this, I had to realize I didn't need to check every combination. By using two variables to track the smallest two numbers seen so far, I could reduce the time complexity from O(n³) down to O(n) and completely avoid the Time Limit Exceeded error.
