# 328. Odd Even Linked List
- Difficulty: Medium
- Topic: Linked List

## 1. Problem in My Own Words
- We are given a singly linked list. The first node is considered odd, the second even, the third odd, and so on. We need to group all odd-indexed nodes together followed by all even-indexed nodes while preserving their relative order. We must do this in O(1) extra space.

## 2. Key Idea / Pattern**
Optimized: In-Place Pointer Manipulation(Split and Merge)

- Instead of creating new lists, we can separate the linked list into two sub-lists (odd and even) by rewiring the next pointers as we traverse. We save the head of the even list, and once the traversal finishes, we connect the tail of the odd list to the head of the even list.

## 3. Step-by-Step Approach
1, Handle edge cases: if head is None or there is only one node, return head.
2, Initialize odd = head, even = head.next, and save even_head = even.
3, Loop while even is not None and even.next is not None.
4, Advance odd pointer: odd.next = even.next, then odd = odd.next.
5, Advance even pointer: even.next = odd.next, then even = even.next.
6, After the loop, attach the even list to the end of the odd list: odd.next = even_head. Return head.

## 4. Walkthrough on an Example
- Input: 1 -> 2 -> 3 -> 4 -> 5

- odd = 1, even = 2, even_head = 2.
- Loop 1: 1 points to 3 (odd=3), 2 points to 4 (even=4).
- Loop 2: 3 points to 5 (odd=5), 4 points to None (even=None).
- Loop ends. 5 points to even_head (2).
- Result: 1 -> 3 -> 5 -> 2 -> 4.

## 5. Complexity
- Time: `O(n)`. We traverse the linked list once.
- Space: `O(1)`. We only use a few pointer variables (odd, even, even_head).

## 6. Edge Cases
- Empty list: head = None, returns None.
- Single node: `[1]`, returns `[1]`.
- Two nodes: `[1, 2]`, odd is 1, even is 2, odd.next = even_head (1 -> 2), returns `[1, 2]`.
- Even number of nodes: `[1, 2, 3, 4]`, returns `[1, 3, 2, 4]`.
- Odd number of nodes: `[1, 2, 3, 4, 5]`, returns `[1, 3, 5, 2, 4]`.

## 7. Attempts and Mistakes
- The mistake i made solving this problem is not checking even and even.next in the while condition, which can cause an AttributeError when trying to access .next on None.
