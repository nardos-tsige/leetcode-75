# 374. Guess Number Higher or Lower
- Difficulty: Easy
- Topic: Binary Search

**1. Problem in My Own Words**
- The computer picks a secret number between 1 and n. We have a pre-defined function `guess(num)` that returns -1 if our guess is too high, 1 if too low, and 0 if correct. We need to find the secret number with as few calls to `guess()` as possible.

**2. Key Idea / Pattern**
**Optimized: **Binary Search

- Because the numbers from 1 to n are in sorted order, we can use Binary Search. We pick the middle number of our current range. Based on the feedback from `guess()`, we can eliminate half of the remaining numbers, either going left or right, until we find the exact number.

**3. Step-by-Step Approach**
1, Initialize two pointers: `low = 1` and `high = n`.
2, While `low <= high`, calculate the middle point: `mid = (low + high) // 2`.
3, Call `guess(mid)` and store the result.
4, If the result is `0`, we found the number, so return `mid`.
5, If the result is `-1` (guess too high), set `high = mid - 1`. If the result is `1` (guess too low), set `low = mid + 1`.

**4. Walkthrough on an Example**
**Input: **`n = 10`(secret number is 6)

`low = 1`, `high = 10`. `mid = 5`. guess(5) returns 1 (too low). low becomes 6.
`low = 6`, `high = 10`. `mid = 8`. guess(8) returns -1 (too high). high becomes 7.
`low = 6`, `high = 7`. `mid = 6`. guess(6) returns 0. Return 6.

**5. Complexity**
- **Time: **`O(log n)`. We cut the search space in half on every iteration.
- **Space: **`O(1)`. We only use two integer variables (low and high).

**6. Edge Cases**
- n = 1: low = 1, high = 1, mid = 1, guess(1) returns 0, returns 1 immediately.
- Secret number is 1: mid will eventually narrow down to 1, high keeps shrinking.
- Secret number is n: low keeps increasing until it reaches n.

**7. Attempts and Mistakes**
- When I first looked at this problem, my instinct was a brute-force linear search starting from 1 and incrementing by 1 each time. While this works for small numbers, it's O(n) time and causes a Time Limit Exceeded error when n is huge(it's like 2 billion).
