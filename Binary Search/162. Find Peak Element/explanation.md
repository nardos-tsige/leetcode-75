# 162. Find Peak Element
- Difficulty: Medium
- Topic: Array, Binary Search

**1. Problem in My Own Words**
- We are given an array of integers. A peak element is one that is strictly greater than its immediate left and right neighbors. The edges are treated as negative infinity. We need to return the index of any peak element. The solution must run in O(log n) time.

**2. Key Idea / Pattern**
**Optimized: **Binary Search

Even though the array is not fully sorted, it has local slopes. If we look at the middle element `mid` and compare it to its right neighbor `mid + 1`:
- If `nums[mid] < nums[mid + 1]`, we are going uphill. The peak must be to the right.
- If `nums[mid] > nums[mid + 1]`, we are going downhill. The peak is either at `mid` or to the left.
This allows us to eliminate half the array each time, just like Binary Search.

**3. Step-by-Step Approach**
1, Initialize two pointers: `left = 0` and `right = len(nums) - 1`.
2, While `left < right`, calculate the middle index: `mid = (left + right) // 2`.
3, Compare `nums[mid]` with `nums[mid + 1]`.
4, If `nums[mid] < nums[mid + 1]`, the peak is to the right, so set `left = mid + 1`.
5, Otherwise, the peak is at `mid` or to the left, so set `right = mid`. When the loop ends, `left` and `right` meet at the peak, so return `left`.

**4. Walkthrough on an Example**
**Input: **`nums = [1, 2, 3, 1]`

`left = 0`, `right = 3`.
`mid = 1`. `nums[1] = 2`, `nums[2] = 3`. Since 2 < 3, go right: `left = 2`.
`left = 2`, `right = 3`.
`mid = 2`. `nums[2] = 3`, `nums[3] = 1`. Since 3 > 1, go left: `right = 2`.
`left == right == 2`. Loop ends. Return 2.

**5. Complexity**
- **Time: **`O(log n)`. We halve the search space on every iteration.
- **Space: **`O(1)`. We only use two pointer variables (left and right).

**6. Edge Cases**
- Single element: `[1]`, `left = 0`, `right = 0`, loop doesn't run, returns 0.
- Strictly increasing: `[1, 2, 3, 4]`, always goes right, returns the last index (3).
- Strictly decreasing: `[4, 3, 2, 1]`, always goes left, returns the first index (0).
- Multiple peaks: `[1, 3, 2, 4, 1]`, returns one of the peaks (index 1 or 3), both are valid.

**7. Attempts and Mistakes**
- When I first looked at this problem, my instinct was to just loop through the array linearly and check each element against its neighbors. While this works, it is `O(n)` time and fails the problem's strict requirement to run in `O(log n)` time.
