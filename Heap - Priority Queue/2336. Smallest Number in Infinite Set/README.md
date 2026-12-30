# 2336. Smallest Number in Infinite Set
- Difficulty: Medium
- Topic: Heap (Priority Queue)

## 1. Problem in My Own Words
- We have an infinite set of positive integers starting from 1. We need to implement a class with popSmallest() which removes and returns the minimum number in the set, and addBack(num) which inserts num back into the set if it's not already present.

## 2. Key Idea / Pattern
Optimized: Min-Heap + Hash Set + Pointer

- Since the set is infinite, we cannot store all numbers. Instead, we keep a pointer `curr` for the smallest natural number never popped yet. If a number smaller than `curr` is added back, we store it in a Min-Heap along with a Hash Set to prevent duplicate insertions.

## 3. Step-by-Step Approach
1, In __init__, set curr = 1, an empty min-heap, and an empty set `added`.
2, In popSmallest(): if the heap is not empty, pop the minimum from the heap, remove it from `added`, and return it.
3, Otherwise, return curr and increment curr by 1.
4, In addBack(num): only if num < curr and num is not already in `added`, push num to the heap and add it to `added`.

## 4. Walkthrough on an Example
- popSmallest() -> returns 1, curr=2.
- addBack(1) -> 1 < 2, push 1 to heap, added={1}.
- popSmallest() -> heap top is 1, pop and return 1, added={}.
- popSmallest() -> heap empty, return 2, curr=3.
- popSmallest() -> heap empty, return 3, curr=4.
- addBack(2) -> 2 < 4, push 2 to heap, added={2}.
- popSmallest() -> heap top is 2, pop and return 2.

**5. Complexity**
- Time: `O(log k)` per operation, where k is the number of elements in the heap (added-back numbers). For an empty heap popSmallest is O(1).
- Space: `O(k)` to store the heap and the set of added-back numbers.

## 6. Edge Cases
- Repeated addBack of same number: prevented by checking `num not in self.added`.
- addBack of a number >= curr: ignored because it has never been popped yet (still naturally in the infinite sequence).
- Calling popSmallest many times in a row: heap empties and curr increments smoothly indefinitely.

## 7. Attempts and Mistakes
- I forgot the Hash Set, which allows duplicate numbers to be pushed into the heap if addBack is called twice on the same number, causing wrong outputs.
