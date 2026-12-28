# 17. Letter Combinations of a Phone Number
- Difficulty: Medium
- Topic: Backtracking

## 1. Problem in My Own Words
- We are given a string of digits from 2 to 9. Each digit maps to letters on a phone keypad. We need to generate all possible letter combinations that the digit string could represent and return them in a list.

## 2. Key Idea / Pattern
Optimized: Backtracking (DFS)

- This is a classic decision tree problem. At each digit position, we branch out to all letters mapped to that digit, append the chosen letter to our current path, recurse to the next digit, and then pop the letter to try the next option.

## 3. Step-by-Step Approach
1, If digits is empty, return an empty list.
2, Create a dictionary mapping digits '2'-'9' to their respective letter strings.
3, Define a recursive backtrack function taking the current digit index.
4, If index equals len(digits), join the current path into a string and add to result list.
5, Otherwise, loop through each letter of the current digit, append it to path, recurse with index + 1, then pop it.

## 4. Walkthrough on an Example
- `Input: digits = "23"`

- idx=0 ('2'): try 'a' -> idx=1 ('3'): try 'd' ("ad"), 'e' ("ae"), 'f' ("af").
- Backtrack and try 'b' -> "bd", "be", "bf".
- Backtrack and try 'c' -> "cd", "ce", "cf".
- Result: `["ad","ae","af","bd","be","bf","cd","ce","cf"]`.

## 5. Complexity
- Time: `O(4^n * n)`, where n is the length of digits. There are up to 4^n combinations and joining each takes O(n).
- Space: `O(n)` for the recursion stack and path buffer (excluding the output list).

## 6. Edge Cases
- Empty string: digits = "", immediately returns `[]`.
- Single digit: digits = "2", returns `["a","b","c"]`.
- Digits with 4 letters: '7' and '9' have 4 letters instead of 3.
- Longer digits: handles up to length 4 easily in constraints.

## 7. Attempts and Mistakes
- When I first looked at this problem, my instinct was to use an iterative approach expanding a list at each digit, which works but allocates new intermediate lists at every step. To make it cleaner, I used recursive backtracking. 
