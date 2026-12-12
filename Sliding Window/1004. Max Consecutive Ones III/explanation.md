## 1004. Max Consecutive Ones III
- Difficulty: Medium
- Topic: Sliding Window

**1. Problem in My Own Words**
- We are given a binary array,`nums` and a number `k`. We are allowed to flip at most `k` zeros into ones. We need to find the maximum number of consecutive 1's we can get after flipping.

**2. Key Idea / Pattern**
**Optimized:** Sliding Window

- Instead of actually flipping the numbers, we can just find the longest subarray that contains at most `k` zeros. We use a sliding window with a left and right pointer. The right pointer expands the window to include new numbers. If the window ever gets more than `k` zeros, we shrink it from the left until we are back to a valid state.

**3. Step-by-Step Approach**
1, Initialize a `left` pointer, a `zero_count` to track zeros in the current window, and a `max_len` to track the best answer.
2, Loop through the array with a `right` pointer.
3, If the new number is a zero, increment `zero_count`.
4, While `zero_count` is greater than `k`, we have too many zeros. Move the `left` pointer forward. If the number leaving the window is a zero, decrement `zero_count`.
5, Once the window is valid again, calculate its length (`right - left + 1`) and update `max_len`.

**4. Walkthrough on an Example**
Input: `nums = [1,1,1,0,0,0,1,1,1,1,0]`, `k = 2`

Initialize `left = 0`, `zero_count = 0`, `max_len = 0`.

- Expand right to index 6. Window is [1,1,1,0,0,0,1]. zero_count is 3, which is > 2.
- Shrink left: left moves until it passes a 0. left becomes 4. Window is [0,0,1]. zero_count is back to 2.
- Calculate length: 6 - 4 + 1 = 3. max_len = 3.

- Continue expanding right. We find a longer window later that has a length of 6. Return 6.

**5. Complexity**
- **Time: **`O(n)`. The right pointer iterates through the array once, and the left pointer moves at most n times.
- **Space:** O(1). We only use integer variables to track the pointers and counts.

**6. Edge Cases**
- k is larger than the number of zeros: [1,0,1], k=3, the window will expand to the whole array, returning the length of the array.
- All zeros, k=0: [0,0,0], k=0, the window will shrink immediately every time, and max_len will be 0.
- All ones, k=0: [1,1,1], k=0, the window expands to the whole array, returns 3.

**7. Attempts and Mistakes**
- When I first looked at this problem, my instinct was to use nested loops to check every possible subarray, count the zeros, and see if they were k or less. While this gave the right answer, it caused an `O(n²)` Time Limit Exceeded error because it recalculates the zero count for every single window.
