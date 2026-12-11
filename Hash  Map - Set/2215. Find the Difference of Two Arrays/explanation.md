# 2215. Find the Difference of Two Arrays
- Difficulty: Easy
- Topic: Array, Hash Table

## 1. Problem in My Own Words
- We are given two integer arrays,`nums1` and `nums2`. We need to find all the distinct numbers in the first array that don't exist in the second array, and all the distinct numbers in the second array that don't exist in the first array. We return these two lists in a single list.

## 2. Key Idea / Pattern
**Optimized: ** Sets

= Searching for a number inside a list takes `O(n)` time. But if we convert our lists into Sets, checking if a number exists takes `O(1)` time. Sets also automatically remove any duplicate numbers, which is exactly what the problem asks for.

## 3. Step-by-Step Approach
1, Convert `nums1` into a set to remove duplicates and allow O(1) lookups. Call it `set1`.
2, Convert `nums2` into a set to do the same. Call it `set2`.
3, Create a list `diff1` containing every number in `set1` that is not in `set2`.
4, Create a list `diff2` containing every number in `set2` that is not in `set1`.
5, Return a list containing `diff1` and `diff2`.

## 4. Walkthrough on an Example
Input: `nums1 = [1, 2, 3]`, `nums2 = [2, 4, 6]`

Create set1 = {1, 2, 3}.
Create set2 = {2, 4, 6}.

Check set1 against set2:
1 is not in set2. Add to diff1.
2 is in set2. Skip.
3 is not in set2. Add to diff1.
`diff1 = [1, 3]`.

Check set2 against set1:
2 is in set1. Skip.
4 is not in set1. Add to diff2.
6 is not in set1. Add to diff2.
diff2 = `[4, 6]`.

Return `[[1, 3], [4, 6]]`.

## 5. Complexity
- **Time: **`O(N + M)`. Creating the sets takes `O(n)` and `O(m)` time. Checking if elements exist in a set takes `O(1)` time, so the list comprehensions take `O(n)` and `O(m)` time.
- **Space: **`O(N + M)`. We create two new sets that can hold up to N and M elements.

## 6. Edge Cases
- No differences at all: `nums1 = [1, 2]`, `nums2 = [1, 2]`, returns `[[], []]`.
- One array is empty: `nums1 = []`, `nums2 = [1, 2]`, returns `[[], [1, 2]]`.
- Arrays contain duplicates: `nums1 = [1, 1, 2]`, `nums2 = [2, 2, 3]`, sets handle the duplicates automatically, returning `[[1], [3]]`.

## 7. Attempts and Mistakes
- When I first looked at this problem, my instinct was to use nested loops to compare every element in the first array with every element in the second array. This gives an `O(n * m)` time complexity, which is too slow and causes a Time Limit Exceeded error on large arrays.
- Another mistake I made was forgetting to remove duplicates. The problem asks for distinct integers, so if I just used lists, I would end up with duplicate answers.
