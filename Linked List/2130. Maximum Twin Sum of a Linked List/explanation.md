# 2130. Maximum Twin Sum of a Linked List
- Difficulty: Medium
- Topic: Linked List

## 1. Problem in My Own Words
- We are given a linked list of even length n. Node i and node(n - 1 - i) are twins. We need to calculate the sum of each twin pair and return the maximum sum.

## 2. Key Idea / Pattern
Optimized: Fast/Slow Pointers + Reverse Linked List

- We can split the linked list in half, reverse the second half in place, and then walk both halves simultaneously to find the maximum pair sum. This uses `O(1)` extra space.

## 3. Step-by-Step Approach
1, Initialize slow = head and fast = head. Move slow by 1 step and fast by 2 steps until fast reaches the end. Now slow is at the start of the second half.
2, Reverse the linked list starting from slow using prev, curr, and nxt pointers.
3, Now prev points to the head of the reversed second half.
4, Initialize first = head and second = prev, and max_sum = 0.
5, Walk both pointers together until second is None. Update max_sum with max(max_sum, first.val + second.val). Return max_sum.

## 4. Walkthrough on an Example
- Input: `5 -> 4 -> 2 -> 1`

- Slow ends at 2. Reverse second half: 1 -> 2.
- first = 5, second = 1 -> sum = 6.
- first = 4, second = 2 -> sum = 6.
- Return 6.

## 5. Complexity
- Time: `O(n)`.
- Space: `O(1)`. All pointer modifications happen in place.

## 6. Edge Cases
- List of length 2: `[1, 2]`, slow = 2, reversed = 2, pair sum = 3.
- All equal values: `[5, 5, 5, 5]`, max sum = 10.
- Negative values: `[-1, -2, -3, -4]`, max sum works correctly because max_sum is initialized from valid sums or very small number.

## 7. Attempts and Mistakes
- At first, I made a mistake when reverse i forgot to save curr.next before overwriting curr.next = prev, which breaks the chain and loses the rest of the list.
