# 2542. Maximum Subsequence Score
- Difficulty: Medium
- Topic: Heap(Priority Queue)

## 1. Problem in My Own Words
- We are given two arrays `nums1` and `nums2` and an integer `k`. We need to select k indices to maximize (sum of selected nums1) * (minimum of selected nums2).

## 2. Key Idea / Pattern
Optimized: Sorting + Min-Heap

- If we sort the pairs by nums2 in descending order, then as we iterate through the list, the current nums2 value is guaranteed to be the minimum of any subset chosen from the prefix so far. To maximize the sum part for this fixed minimum, we maintain a min-heap of the k largest nums1 values seen so far.

## 3. Step-by-Step Approach
1, Pair nums1 and nums2 and sort them in descending order by nums2.
2, Initialize an empty min-heap, total = 0, and best = 0.
3, Loop through each (num2, num1) pair.
4, Push num1 into the heap and add num1 to total.
5, If heap size exceeds k, pop the smallest element and subtract it from total.
6, Once heap size is exactly k, calculate total * num2 and update best. Return best.

## 4. Walkthrough on an Example
- Input: `nums1 = [1, 3, 3, 2]`, `nums2 = [2, 1, 3, 4]`, `k = 3`

- Sorted pairs: (4,2), (3,3), (2,1), (1,3)
- Push 2 -> total=2
- Push 3 -> total=5
- Push 1 -> total=6, size=3 -> score = 6 * 2 = 12
- Push 3 -> pop 1 -> heap has 2,3,3 -> total=8, size=3 -> score = 8 * 1 = 8
- Return 12.

## 5. Complexity
- Time: `O(n log n + n log k)`. Sorting takes `O(n log n)`, and each of the n elements is pushed/popped from a heap of size at most `k`.
- Space: `O(n + k)` for the sorted pairs list and heap.

## 6. Edge Cases
- k = 1: heap size stays 1, effectively maximizes num1 * num2 for each pair.
- k = n: all elements are included, min nums2 is the global min, total is sum of all nums1.
- Duplicate values: zip and sort handle duplicates naturally, and heap allows duplicate nums1 values.
- Large products: Python handles arbitrary precision integers without overflow.

## 7. Attempts and Mistakes
- I made a common mistake when sorting in ascending order instead of descending; since we want the current element to be the bottleneck(minimum), we must process nums2 from largest to smallest so all previously considered elements have nums2 >= current num2.
