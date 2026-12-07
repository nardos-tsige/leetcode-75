## 1679. Max Number of K-Sum Pairs
- Difficulty: Medium
- Topic: Two Pointers
# 1. Problem in My Own Words
- We are given an array of integers and a target number, k. what we need to find is, pairs of numbers in the array that add up exactly to k. When we find a pair, we remove them from the array and count it as one operation. The goal here is to find the maximum number of operations we can perform. Since removing
  elements creates a lot of overhead, we just need to count how many unique pairs we can form without reusing the same number twice. Then, returning that unique number of pairs.
# 2. Key Idea / Pattern
**Optimized:** Sorting plus, Two Pointers pattern 
- First we initialize two pointers, one from the start and the other from.(but here, using two pointers needs the array to be sorted, so assume that in consideration, we sorted everything first)
Then as we iterate in both ways we check if their sum equals with the given value k. If their sum is too small, we move the left pointer right to get a bigger number. If the sum is too big, we
move the right pointer left to get a smaller number. If it matches k, we count the pair and move both pointers inward.

# 3. Step-by-Step Approach
1, Sort the input array `nums` in ascending order.
2, Initialize two pointers, `left = 0` and `right = len(nums) - 1`, and set an `operations` counter to 0.
3, While `left < right`, calculate the sum of the elements at the two pointers.
4, If the sum equals `k`, we found a valid pair: increment `operations`, move `left` forward, and move `right` backward.
5, If the sum is less than `k`, increment `left` (we need a larger sum). If it's greater than `k`, decrement `right` (we need a smaller sum). Return operations 
when the pointers meet or cross.
# 4. Walkthrough on an Example
** Input: ** `nums = [3, 1, 3, 4, 3]`, `k = 6`

- Initialize: Sort the array → [1, 3, 3, 3, 4]. left = 0, right = 4, operations = 0.
- Loop 1: left = 0 (value 1), right = 4 (value 4). Sum = 5. 5 < 6, so we need a bigger number. Increment left to 1.
- Loop 2: left = 1 (value 3), right = 4 (value 4). Sum = 7. 7 > 6, so we need a smaller number. Decrement right to 3.
- Loop 3: left = 1 (value 3), right = 3 (value 3). Sum = 6. Valid pair! Increment operations to 1. Move left to 2, move right to 2.
- Pointers meet (left == right). Loop ends. Return operations = 1.
# 5. Complexity
**Time: **`O(n log n)`. Sorting the array takes `O(n log n)` time. The two-pointer traversal takes `O(n)` time. Overall, the sorting step dominates the time complexity.( `O(n log n)` + `O(n)` = `O(n)` )
**Space: ** `O(n)`. The two-pointer logic only uses a few variables (constant space). However, depending on the language, sorting might take `O(n)` extra space 
under the hood(like in Python's Timsort).
# 6. Edge Cases
- No valid pairs: [1, 2, 3], k = 10, the loop finishes and returns 0.
- All elements are the same: [2, 2, 2, 2], k = 4, finds two pairs and correctly returns 2.
- Only one element: [5], k = 5, left == right immediately, loop never runs, returns 0.
- Duplicate numbers on the same side: [1, 1, 1, 5], k = 6, pairs the first 1 with 5, the remaining 1s are skipped correctly.
# 7. Attempts and Mistakes
- **Attempts: **When I first looked at this problem, my instinct was to use two nested loops to check every possible pair of numbers, using a visited array to make sure I
didn't reuse numbers. While this logic is correct, it resulted in an `O(n²)` time complexity, which is way too slow and caused a Time Limit Exceeded error. To fix this, I 
had to realize that sorting the array allows us to use the two-pointer approach, dropping the time down to `O(n log n)`. Another common mistake is using a Hash Map but forgetting 
to handle the case where two identical numbers pair up (e.g., `[3, 3]` and `k=6`), which can accidentally reuse the same element. But, I attached the brute force solution too!






  
