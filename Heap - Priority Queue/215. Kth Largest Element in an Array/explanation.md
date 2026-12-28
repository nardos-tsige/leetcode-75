# 215. Kth Largest Element in an Array
- Difficulty: Medium
- Topic: Array, Heap (Priority Queue), Quickselect

## 1. Problem in My Own Words
- We are given an array of integers and an integer k. We need to return the k-th largest element in sorted order, counting duplicates.

## 2. Key Idea / Pattern
Optimized: Min-Heap of Size K

- Instead of sorting the whole array in O(n log n), we can keep a min-heap of size k containing the k largest elements seen so far. For each number, we push it to the heap and if the size exceeds k, we pop the smallest one. At the end, the top of the min-heap is the k-th largest element.

## 3. Step-by-Step Approach
1, Initialize an empty min-heap.
2, Loop through each number in nums.
3, Push the number onto the heap using heapq.heappush.
4, If the length of the heap exceeds k, pop the smallest element using heapq.heappop.
5, After the loop, return heap[0], which is the k-th largest element.

## 4. Walkthrough on an Example
- Input: `nums = [3, 2, 1, 5, 6, 4], k = 2`

- Push 3 -> [3]
- Push 2 -> [2, 3]
- Push 1 -> [1, 2, 3], pop 1 -> [2, 3]
- Push 5 -> [2, 3, 5], pop 2 -> [3, 5]
- Push 6 -> [3, 5, 6], pop 3 -> [5, 6]
- Push 4 -> [4, 5, 6], pop 4 -> [5, 6]
- Return heap[0] = 5.

## 5. Complexity
- Time: `O(n log k)`. Each of n elements is pushed and possibly popped, each taking O(log k) time.
- Space: `O(k)` to store the min-heap of size k.

## 6. Edge Cases
- k = 1: heap size never exceeds 1, returns the max element.
- k = len(nums): heap holds all elements, returns the min element.
- Duplicate elements: heap handles duplicates naturally because it stores values, not indices.

## 7. Attempts and Mistakes
- At first, my instinct was to just call nums.sort() and return `nums[-k]`, which takes `O(n log n)` time. While it passes, the problem specifically hints at solving without full sorting. I also considered using a max-heap of all elements and popping k times, which takes `O(n + k log n)` time and `O(n)` space. To optimize both time and space, I used a min-heap capped at size k.
