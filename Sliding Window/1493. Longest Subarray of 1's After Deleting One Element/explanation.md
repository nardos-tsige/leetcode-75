# 1493. Longest Subarray of 1's After Deleting One Element
- Difficulty: Medium
- Topic: Sliding Window

**1. Problem in My Own Words**
- We are given a binary array of 1s and 0s, `nums`. We must delete exactly one element from it. After deleting it, we want to find the longest contiguous block of 1s. If the array only contains 1s, we still have to delete one, so the answer will be the length of the array minus one.

**2. Key Idea / Pattern**
- **Optimized: **Sliding Window

- Instead of actually deleting elements(which shifts the array and takes extra time), we can use a sliding window. The window represents the subarray we are looking at. Since we are allowed to delete exactly one element, our window can contain at most one 0. If our window ever contains two 0s, it's invalid, so we shrink the window from the left until we are back to one 0.

**3. Step-by-Step Approach**
1, Initialize left = 0, zero_count = 0, and max_len = 0.
2, Loop through the array with a right pointer.
3, If nums[right] == 0, increment zero_count.
4, While zero_count > 1, shrink the window by moving left forward. If nums[left] == 0, decrement zero_count.
5, Calculate the current length as right - left (we do not add 1 because we must delete one element from the window). Update max_len with the maximum value found.

**4. Walkthrough on an Example**
- **Input: **`nums = [1, 1, 0, 1]`

Initialize left = 0, zero_count = 0, max_len = 0.

Right = 0: Value is 1. zero_count remains 0. Window length = 0 - 0 = 0. max_len = 0.
Right = 1: Value is 1. zero_count remains 0. Window length = 1 - 0 = 1. max_len = 1.
Right = 2: Value is 0. zero_count becomes 1. Window length = 2 - 0 = 2. max_len = 2.
Right = 3: Value is 1. zero_count remains 1. Window length = 3 - 0 = 3. max_len = 3.

Return max_len (3).

**5. Complexity**
- **Time: **`O(n)`. The right pointer iterates through the array once, and the left pointer moves at most n times.
- **Space: **`O(1)`. We only use integer variables to track the window and zero count.

**6. Edge Cases**
- All ones: `[1, 1, 1]`, the window covers everything, but right - left = 3 - 0 = 2, which correctly accounts for deleting one element.
- All zeros: `[0, 0, 0]`, the window will always have a length of 0 because we have to delete the zero we find, resulting in 0.
- Single element: `[1]` or `[0]`, right - left will equal 0, returning 0.

**7. Attempts and Mistakes**
- When I first looked at this problem, my instinct was to literally simulate the problem by looping through the array, skipping one element at a time, and then scanning the rest of the array to count the longest streak of 1s. While this gave the correct answer, using nested loops resulted in an O(n²) time complexity, which caused a Time Limit Exceeded error.
