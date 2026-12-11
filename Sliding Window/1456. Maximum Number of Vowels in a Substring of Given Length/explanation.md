# 1456. Maximum Number of Vowels in a Substring of Given Length
- Difficulty: Medium
- Topic: Sliding Window

## 1. Problem in My Own Words
- We are given a string, `s` and an integer `k`. We need to find the maximum number of vowels present in any contiguous substring of exactly length `k`. The vowels given are a, e, i, o, and u.

## 2. Key Idea / Pattern
**Optimized: **Sliding Window

- Instead of counting the vowels in every substring from scratch, we can use a sliding window. We count the vowels in the first window of length `k`. Then, we slide the window to the right one step at a time. When the window moves, one character leaves the left side and a new character enters the right side. We just subtract 1 if the leaving character is a vowel, and add 1 if the entering character is a vowel.

## 3. Step-by-Step Approach
1, Create a set of vowels for fast lookup.
2, Count the number of vowels in the very first window(from index 0 to k-1) and store it as `current_vowels`.
3, Set `max_vowels` equal to `current_vowels`.
4, Loop from index `k` to the end of the string to slide the window.
5, If the new character entering the window is a vowel, increment `current_vowels`. If the old character leaving the window is a vowel, decrement `current_vowels`. Update `max_vowels` with the maximum seen so far.

## 4. Walkthrough on an Example
- **Input: **`s = "abciiidef", k = 3`

- First window: "abc" -> has 1 vowel ('a'). `current_vowels = 1`, `max_vowels = 1`.

Slide to "bci": 'b' leaves (not a vowel), 'i' enters (vowel). current_vowels becomes 2. max_vowels = 2.
Slide to "cii": 'c' leaves (not a vowel), 'i' enters (vowel). current_vowels becomes 3. max_vowels = 3.
Slide to "iii": 'i' leaves (vowel), 'i' enters (vowel). current_vowels stays 3. max_vowels = 3.
Slide to "iid": 'i' leaves (vowel), 'd' enters (not a vowel). current_vowels becomes 2.
Slide to "ide": 'i' leaves (vowel), 'e' enters (vowel). current_vowels stays 2.
Slide to "def": 'i' leaves (vowel), 'f' enters (not a vowel). current_vowels becomes 1.

Return max_vowels (3).

## 5. Complexity
- **Time: **`O(n)`. We iterate through the string exactly once. The initial window takes O(k), and the sliding takes O(n-k), which totals O(n).
- **Space:** `O(1)`. We only use a few integer variables to store the counts. The set of vowels takes O(1) space because it is always exactly 5 characters.

## 6. Edge Cases
- k equals the length of the string: "abc", k=3, the loop for sliding won't run, it will just return the vowel count of the whole string.
- No vowels in the string: "bcdfg", k=2, current_vowels stays 0, returns 0.
- All vowels in the string: "aeiou", k=2, the window will constantly have 2 vowels, returns 2.

## 7. Attempts and Mistakes
- When I first looked at this problem, my instinct was to use nested loops to check every possible substring of length `k` and manually count the vowels in each one. While this logic is correct, it gave an `O(n * k)` time complexity, which is too slow and causes a Time Limit Exceeded error on large strings. I attached this brute-force code to show my solving curve, though.
