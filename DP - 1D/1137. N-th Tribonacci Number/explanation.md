# 1137. N-th Tribonacci Number
- Difficulty: Easy
- Topic: Dynamic Programming

## 1. Problem in My Own Words
- We are given an integer n. The Tribonacci sequence starts with T0 = 0, T1 = 1, T2 = 1, and each next term is the sum of the previous three terms. We need to return the value of Tn.

## 2. Key Idea / Pattern
- Optimized: Iterative Dynamic Programming (Space-Optimized)

- To compute Tn, we only ever need the previous three values. Instead of storing all terms in an array or using recursion, we can maintain just three variables for the last three terms and slide them forward each iteration.

## 3. Step-by-Step Approach
1, Handle base cases: if n == 0 return 0; if n == 1 or n == 2 return 1.
2, Initialize three variables: a = 0, b = 1, c = 1.
3, Loop from 3 to n inclusive.
4, Update a, b, c = b, c, a + b + c simultaneously.
5, After the loop, c holds Tn. Return c.

## 4. Walkthrough on an Example
- Input: n = 4
- Start: a=0, b=1, c=1
- i=3: a=1, b=1, c=2
- i=4: a=1, b=2, c=4
- Return c = 4.

## 5. Complexity
- Time: `O(n)`. Single loop from 3 to n.
- Space: `O(1)`. Only three variables (a, b, c) are used.

## 6. Edge Cases
- n = 0: returns 0 immediately.
- n = 1 or n = 2: returns 1 immediately.
- n = 3: loop runs once, returns 2.
- Large n (e.g., 37): fits in 32-bit integer as guaranteed by LeetCode.

## 7. Attempts and Mistakes
- When I first looked at this problem, my instinct was to write plain recursion matching the formula, which takes `O(3^n)` time and causes a Time Limit Exceeded error. I attached the code though.
- I made a mistake updating a, b, c sequentially instead of simultaneously(tuple unpacking in Python), which overwrites values before they are used.
