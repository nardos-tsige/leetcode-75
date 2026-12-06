## 151. Reverse Words in a String
- Difficulty: Medium
- Topic: String, Two Pointers
# 1. Problem in My Own Words
- We are given a string of words separated by spaces. We need to reverse the order of the words. The tricky part is the spaces: the input might have multiple spaces
  between words, or leading spaces. The final output must have the words in reverse order, separated by exactly one space, with no leading or trailing spaces.
# 2. Key Idea / Pattern
**Optimized: ** Built-in String Manipulation (Split, Reverse, Join)
- We can lean on Python's powerful built-in string methods. We split the string into a list of words(which automatically handles all the messy extra spaces), reverse 
that list, and then join the words back together using a single space, simply.
# 3. Step-by-Step Approach
1, Use Python's `s.split()` method without any arguments to break the string into a list of words, which automatically removes leading, trailing, and duplicate spaces.
2, Reverse the list of words using `words.reverse()` or list slicing `words[::-1]`.
3, Use `" ".join(words)` to concatenate the reversed words back into a single string, placing exactly one space between each word.
4, Return the resulting string.

# 4. Walkthrough on an Example
**Input: ** s = " the sky is blue "
- Initialize: We will use the optimized one-liner approach.
- Step 1: s.split() reads through the string, ignoring the leading spaces, and collecting characters until it hits a space. It handles the double spaces between "sky" and "is" by ignoring them. Result: ['the', 'sky', 'is', 'blue'].
- Step 2: Reverse the list. Result: ['blue', 'is', 'sky', 'the'].
- Step 3: " ".join(['blue', 'is', 'sky', 'the']) combines them with exactly one space. Result: "blue is sky the".
- Return "blue is sky the".
# 5. Complexity
**Time: ** `O(n)` - The `split()` operation scans the string once, the `reverse()` takes `O(k)` where `k` is the number of words (at most n), and `join()` takes `O(n)`. Overall, it's linear 
time relative to the length of the string.
**Space:** `O(n)`. We need to store the list of words.
# 6. Edge Cases
- Multiple spaces between words: `"a b"`, `s.split()` handles this automatically, returning `["a", "b"]`.
- Leading or trailing spaces: `" hello "`, `s.split()` automatically trims these.
- Only one word: `"hello"`, reverses to `["hello"]`, joins to `"hello"`.
- Empty string: `""`, `split()` returns `[]`, joining returns `""`(though the problem usually guarantees at least one word).

# 7. Attempts and Mistakes
- When I first looked at this problem, my immediate thought was to split the string into words, reverse the list, and join them—which is exactly the optimized approach! However, a common trap is using `s.split(" ")` instead of `s.split()`
- , which treats consecutive spaces as empty strings and causes double spaces in the final output. 
