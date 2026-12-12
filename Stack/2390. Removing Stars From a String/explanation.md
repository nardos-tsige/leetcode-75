# 2390. Removing Stars From a String
- Difficulty: Medium
- Topic: String, Stack
## 1. Problem in My Own Words
- We are given a string containing characters, `s` and stars. Whenever a star appears, it removes itself and the closest non-star character to its left. We 
need to process all the stars and return the final string.
## 2. Key Idea / Pattern
**Optimized: **Stack
- This problem perfectly matches the Last-In, First-Out (LIFO) behavior of a Stack. We can iterate through the string and build our result. When we see a normal
  character, we push it onto the stack. When we see a star, we pop the most recent character off the stack, effectively deleting the closest character to the left.
## 3. Step-by-Step Approach
1, Initialize an empty list to act as our stack.
2, Loop through each character in the string.
3, If the character is a star, pop the top element off the stack.
4, If the character is a normal letter, append it to the stack.
5, Once the loop is done, join the characters in the stack together into a single string and return it.
## 4. Walkthrough on an Example
**Input: ** `s = "leet**cod*e"`

Read 'l', 'e', 'e', 't'. Stack is `['l', 'e', 'e', 't']`.
Read '*'. Pop 't'. Stack is `['l', 'e', 'e']`.
Read '*'. Pop 'e'. Stack is `['l', 'e']`.
Read 'c', 'o', 'd'. Stack is `['l', 'e', 'c', 'o', 'd']`.
Read '*'. Pop 'd'. Stack is `['l', 'e', 'c', 'o']`.
Read 'e'. Stack is `['l', 'e', 'c', 'o', 'e']`.
Join stack to get "lecoe".
## 5. Complexity
- **Time: **`O(n)`. We iterate through the string exactly once. List appends and pops take `O(1)` time. Joining the stack at the end takes `O(n)`.
- **Space: **`O(n)`. In the worst-case scenario(no stars), the stack will hold all n characters.
## 6. Edge Cases
- All stars: s = "***", the stack will try to pop from an empty list and crash. (Note: LeetCode guarantees the input is valid so this won't happen, but good to be aware).
- No stars: s = "abc", the stack will just collect all characters, and join returns "abc".
- Stars at the beginning: s = "*a", this would crash because there is no character to the left to delete. Again, LeetCode guarantees this won't happen.
- Deleting everything: s = "a*b*", stack becomes empty, join returns "".
## 7. Attempts and Mistakes
- When I first looked at this problem, I thought about finding the star, slicing the string to remove the character to its left, and then doing it again for the next star. While this logic works, it creates a brand new string in memory every single time a star is found. This resulted in an O(n²) time complexity
