# 136. Single Number
- Difficulty: Easy
- Topic: Array, Bit Manipulation

## 1. Problem in My Own Words
- We are given a non-empty array of integers, `nums` where every element appears twice except for one element which appears only once. We need to find and return that single element in O(n) time and O(1) extra space.
## 2. Key Idea / Pattern
Optimized: Bit Manipulation (XOR)

- XOR has three useful properties: a ^ a = 0, a ^ 0 = a, and XOR is commutative/associative. If we XOR all numbers in the array together, all pairs of identical numbers cancel each other out to 0, leaving only the single unique number.

## 3. Step-by-Step Approach
1, Initialize a result variable res = 0.
2, Loop through each number x in nums.
3, Update res = res ^ x.
4, After the loop finishes, return res.

## 4. Walkthrough on an Example
- Input: `nums = [4, 1, 2, 1, 2]`

- res = 0
- res ^= 4 -> 4
- res ^= 1 -> 5
- res ^= 2 -> 7
- res ^= 1 -> 6
- res ^= 2 -> 4
- Return 4.

## 5. Complexity
- Time: `O(n)`. We iterate through the array exactly once.
- Space: `O(1)`. Only one integer variable (res) is used.

## 6. Edge Cases
- Single element: [5] -> res = 0 ^ 5 = 5.
- Negative numbers: XOR works on two's complement bit representations, so negative numbers work fine.
- Zero as the single number: works because 0 ^ 0 = 0 and other pairs cancel out.
- Large array: linear time passes easily.

## 7. Attempts and Mistakes
- When I first looked at this problem, my instinct was to use a set or dictionary to count frequencies or cancel pairs, which uses O(n) extra space and violates the constant space constraint. Another idea was sorting, which takes O(n log n) time. To meet both constraints, I used the XOR trick. A common mistake is forgetting to initialize res to 0, or trying to use arithmetic subtraction/addition which fails if the numbers are negative or unsorted.
