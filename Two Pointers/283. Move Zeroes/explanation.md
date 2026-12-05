# 283. Move Zeroes
- Difficulty: Easy
- Topic: Array
# 1. Problem in My Own Words
- We are given an array which contains integers. Move the 0's to the end of the array while we maintain the relative order of the non-zero elements. BUT!!! There's a Note, a rule, we
  must follow. It says do this **in-place**(which i forgot to see at first and made errors).
## 2. Key Idea / Pattern
**Optimized: Two pointers**
  - We initialize 2 pointers(`last_non_zero` and `i`). `last_non_zero` keeps track of where the next non-zero number should go, starting from 0. `i` scans for non-zero numbers, and whenever
    it finds them, it just swaps them.
## 3. Step-by-Step Approach
1, Initialize a pointer `last_non_zero` to `0` to track where the next non-zero element should be placed.
2, Loop through the array with a standard index `i` from start to finish.
3, Check if the current element `nums[i]` is not equal to zero.
4, If it is non-zero, swap `nums[last_non_zero]` with `nums[i]`, which pushes zeros to the back.
5, Increment the `last_non_zero` pointer by 1 to prepare for the next non-zero number.

## 4. Walkthrough on an Example
**Input**: `nums = [0, 1, 0, 3, 12]`
- Initialize: `last_non_zero` = 0.

- Loop 1(`i = 0`):
  `nums[0]` is 0. It's a zero, so we do nothing.

- Loop 2(`i = 1`):
  `nums[1]` is 1 (non-zero).
  Swap `nums[last_non_zero]` (index 0) with `nums[i]` (index 1).
  Array becomes: `[1, 0, 0, 3, 12]`.
  Increment `last_non_zero` to 1.

- Loop 3 (`i = 2`):
  `nums[2]` is 0. Do nothing.

- Loop 4 (`i = 3`):
  `nums[3]` is 3 (non-zero).
  Swap `nums[1]` (the zero) with nums[3] (the 3).
  Array becomes: `[1, 3, 0, 0, 12]`.
  Increment last_non_zero to 2.

- Loop 5 (`i = 4`):
  `nums[4]` is 12 (non-zero).
  Swap `nums[2]` (the zero) with `nums[4]` (the 12).
  Array becomes: `[1, 3, 12, 0, 0]`.
  Increment last_non_zero to 3.
End of loop: The array is now `[1, 3, 12, 0, 0]`. We're done here!
## 5. Complexity
- **Time:** `O(n)`. We iterate through the array exactly once.
- **Space: ** The optimized two-pointer approach is `O(1)`. We only use a couple of integer variables (`last_non_zero` & `i`) to track our positions.
# 6. Edge Cases
- All zeros: `[0, 0, 0]`, The if `nums[i] != 0` condition is never met, so no swaps happen. Array stays the same.
- No zeros: `[1, 2, 3]`, The pointer `i` and `last_non_zero` move together. The swap is essentially a number swapping with itself. Array stays the same.
- Only one element: `[0]` or `[1]`, The loop runs once and exits normally.
- Zeros at the very end: `[1, 0]`, 1 swaps with itself, pointer moves to 1. `0` is ignored. Array stays `[1, 0]`.
# 7. Attempts and Mistakes
**Mistakes: ** When I started to solve this problem, I used **a new array** to collect the non-zero elements of the string put them at the front, and then fill the rest with zeros(Which is strictly prohibited on the first lines of the instruction, I haven't seen
  that at first).
