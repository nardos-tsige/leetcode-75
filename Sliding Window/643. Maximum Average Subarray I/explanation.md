## 643. Maximum Average Subarray I
- Difficulty: Easy
- Topic: Array, Sliding Window
# 1. Problem in My Own Words
- We're given an array of integers `nums` consisting n integers, and an integer `k`. So, what expected from us is that we find a contiguous subarray whose length is equal to k that has the maximum average value
  and return this value. But, here only a calculation error less than 10^-5 is accepted.
# 2. Key Idea / Pattern
**Optimized Pattern: ** Sliding Window
- Instead of recalculating the sum of every k-length subarray from scratch, we maintain a "window" of size k. As the window moves one step to the right and adding a new element to the window, we just simply subtract the number
  that's found on the very beignning of the intended sum group.
# 3. Step-by-Step Approach
1, Calculate the sum of the very first `k` elements and store it as `current_sum`.
2, Initialize `max_sum` to equal `current_sum`.
3, Slide the window from index `k` to the end of the array. For each step:
4, Update the sum by subtracting the element going out (`nums[i - k]`) and adding the element coming in (`nums[i]`).
5, Compare `current_sum` with `max_sum` and update `max_sum` if the current is larger. Finally, return `max_sum / k`.
# 4. Walkthrough on an Example
- **Input: ** `nums = [1, 12, -5, -6, 50, 3]`, `k = 4`

Initialize `current_sum` = 1 + 12 - 5 - 6 = 2. `max_sum = 2`.

Loop i = 4 (number is 50):
current_sum = 2 - nums[0] + 50 = 2 - 1 + 50 = 51.
max_sum updates to 51.

Loop i = 5 (number is 3):
current_sum = 51 - nums[1] + 3 = 51 - 12 + 3 = 42.
max_sum stays 51.

Return max_sum / k = 51 / 4 = 12.75.
# 5. Complexity
- **Time: O(n)** We iterate through the array exactly once (after the initial window).
- **Space: O(1)**. We only use a few variables (`current_sum`, `max_sum`) to store our values.
# 6. Edge Cases
- Array length equals k: `[1, 2, 3]`, `k=3`, the loop won't even run, it just returns the average of the whole array.
- Negative numbers: `[-1, -2, -3]`, `k=2`, the sliding window correctly handles negative sums.
- k = 1: `[1, 2, 3]`, `k=1`, the window just slides one by one, finding the max single element.
# 7. Attempts and Mistakes
- **Mistakes:** When I first looked at this problem, my instinct was to use nested loops to calculate the sum of every subarray from scratch. While this logic is correct, it resulted in an `O(n * k)` time complexity, which is too slow and produced TLE. I attached the brute-force solution, though.
