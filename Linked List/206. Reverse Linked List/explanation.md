# 206. Reverse Linked List
- Difficulty: Easy
- Topic: Linked List, Recursion

**1. Problem in My Own Words**
- We are given the head of a singly linked list. We need to reverse the direction of all the arrows (pointers) so that the last node becomes the first node, and the first node becomes the last node. We must return the new head of the reversed list.

**2. Key Idea / Pattern**
**Optimized:** Iterative Two Pointers (Prev and Curr)

- Since a singly linked list only points forward, if we reverse a pointer, we lose access to the rest of the list. To fix this, we use three pointers:
`prev` (the node behind us, starting at None), 
`curr` (the node we are currently on), and 
`nxt` (to temporarily save the rest of the list before we break the link). 
We walk through the list, flip the pointer to face backwards, and shift our pointers forward.

**3. Step-by-Step Approach**
1, Initialize a `prev` pointer to `None` (this will become the new tail) and a `curr` pointer to `head`.
2, Loop while `curr` is not `None`.
3, Inside the loop, save the next node: `nxt = curr.next` (so we don't lose the rest of the list).
4, Reverse the link: set `curr.next = prev`.
5, Move the pointers forward: set `prev = curr` and `curr = nxt`. Finally, return `prev` (which is now the new head of the reversed list).

**4. Walkthrough on an Example**
**Input: **`head = [1, 2, 3]` (1 -> 2 -> 3)

Initialize: `prev = None`, `curr = 1`.

- Loop 1 (curr = 1):
`nxt = 2` (save next).
`curr.next = prev` (1 points to None).
`prev = 1`, `curr = 2`.

- Loop 2 (curr = 2):
`nxt = 3` (save next).
`curr.next = prev` (2 points to 1).
`prev = 2`, `curr = 3`.

- Loop 3 (curr = 3):
`nxt = None` (save next).
`curr.next = prev` (3 points to 2).
`prev = 3`, `curr = None`.

- Loop ends because `curr` is None. Return `prev` (which is 3).
- The list is now 3 -> 2 -> 1.

**5. Complexity**
- **Time: **`O(n)`. We iterate through the linked list exactly once, visiting every node.
- **Space:** `O(1)`. We only use three pointer variables (`prev`, `curr`, `nxt`), taking constant extra space.

**6. Edge Cases**
Empty list: `head = None`, the `while` loop is skipped entirely, and we return `prev` (which is `None`).
Only one node: `head = [1]`, the loop runs once, reverses the pointer to `None`, and returns `1`.
Two nodes: `head = [1, 2]`, correctly swaps them to `2 -> 1`.

**7. Attempts and Mistakes**
**Mistakes:** When I first thought about this problem, I tried to just swap the values of the nodes or change `curr.next` without saving the next node first. If you do `curr.next = prev` without saving `curr.next` into a temporary variable (`nxt`) beforehand, you completely lose the rest of the linked list and your code will crash or return a truncated list. 
