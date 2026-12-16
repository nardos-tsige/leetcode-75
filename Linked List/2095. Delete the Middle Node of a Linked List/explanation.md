# 2095. Delete the Middle Node of a Linked List
- Difficulty: Medium
- Topic: Linked List

## 1. Problem in My Own Words
- We are given the head of a singly linked list. We need to delete the middle node(index n // 2) and return the head of the resulting list and, if the list has only one node, return None.

## 2. Key Idea / Pattern
**Optimized: **Fast and Slow Pointers

- Instead of counting the length first, we can use two pointers moving at different speeds. Fast moves 2 steps and Slow moves 1 step. When Fast reaches the end, Slow will be in the middle. To delete the middle node, we actually need Slow to stop at the node right BEFORE the middle.

## 3. Step-by-Step Approach
1, If the list is empty or has only one node, return None.
2, Initialize slow = head and fast = head.next.next (starting fast two steps ahead so slow stops before the middle).
3, Loop while fast is not None and fast.next is not None.
4, Move slow by 1 step and fast by 2 steps.
5, When the loop finishes, slow is right before the middle node. Skip the middle node by setting slow.next = slow.next.next. Return head.

## 4. Walkthrough on an Example
- **Input: **`1 -> 3 -> 4 -> 7 -> 1 -> 2 -> 6`

- slow = 1, fast = 4.
- Loop 1: slow = 3, fast = 1.
- Loop 2: slow = 4, fast = 6. fast.next is None, stop.
- slow is at 4 (right before 7). Set slow.next = slow.next.next(4 points to 1).
- Return head (1 -> 3 -> 4 -> 1 -> 2 -> 6).

## 5. Complexity
- **Time: **`O(n)`. We traverse the linked list once.
- **Space: **`O(1)`. We only use two pointer variables (slow and fast).

## 6. Edge Cases
- Single node list: `[1]`, return None immediately.
- Two node list: `[1, 2]`, middle index is 1, return `[1]`.
- Three node list: `[1, 2, 3]`, middle is 2, return `[1, 3]`.

## 7. Attempts and Mistakes
- I started fast at head instead of head.next.next. If fast starts at head, slow will land exactly ON the middle node rather than BEFORE it, and you won't be able to delete it without a previous pointer. Starting fast two steps ahead ensures slow stops one step before the middle.
