## 392. Is Subsequence
- Difficulty: Easy
- Topic: Two Pointer
## 1. Problem in My Own Words
- We're given two strings `s` and `t`, so our job is to return `true` if `s` is a subsequence of `t`. otherwise `false`.
- **Subsequence** of a string is a new string that is formed from the original string by deleting some (can be none) of the characters without disturbing the relative
  positions of the remaining characters. (i.e., "ace" is a subsequence of "abcde" while "aec" is not).
## 2. Key Idea / Pattern
**Brute force: ** Filter and Compare
- First, we initialize a pointer to keep tracking of the position in `s` and we iterate through every character of t and compare the char in that position(`i`) with
  the char on t and if that matches perfectly, we just simply increase the index `i`. Finally, we compare the length of s with the index.
**Optimized: ** Two pointer
- First and foremost, we initialize two variables(`i`-pointer for `s` and `j`-pointer for `t`). Then, we iterate through each string using their own pointer and comparing them.
  So if they don't match, we just simply increase the pointer for `t`. if they match, Bingo! We increase the pointer of `s`. At the end we compare the length of `s` with the pointer of `s`.
## 3. Step-by-Step Approach

**Optimized (Two Pointers)**
1, Initialize two pointers: i = 0 for string s and j = 0 for string t.
2, Run a while loop that continues as long as i < len(s) and j < len(t).
3, If s[i] == t[j], it means we matched the current character, so increment i.
4, Always increment j to keep scanning through t for the next match.
5, After the loop, check if i == len(s); if so, all characters were found in order.
 
## 4. Walkthrough on an Example
**Input:** `s` = "abc", `t` = "ahbgdc"
- Optimized Two Pointers:
- Initialize i = 0 (points to 'a'), j = 0 (points to 'a').
- s[0] ('a') == t[0] ('a') → increment i to 1, j to 1.
- s[1] ('b') != t[1] ('h') → increment j to 2.
- s[1] ('b') == t[2] ('b') → increment i to 2, j to 3.
- s[2] ('c') != t[3] ('g') → increment j to 4.
- s[2] ('c') != t[4] ('d') → increment j to 5.
- s[2] ('c') == t[5] ('c') → increment i to 3, j to 6.
- Loop ends because i == len(s). Return True.
## 5. Complexity
**Optimized-Two pointers**
- Time Complexity: `O(len(t))`. We're just looping through t exactly once. 
- Space Complexity: `O(1)`. we're not creating any new strings or arrays. You are only using two integer variables (i and j) to keep track of the indices.
  Integers take up a fixed amount of memory, regardless of how long the strings are.
## 6. Edge Cases
- `s` is empty (`""`): Returns True, because an empty string is technically a subsequence of any string.
- `t` is empty, but `s` is not: Returns `False`, because we can't find `s` in an empty string.
- `s` is longer than `t`: Returns `False`, because it's impossible for `s` to be a subsequence.
- No matches at all: The loop finishes, `i` stays `0`, returns `False`.
- `s` and `t` are identical: Returns `True`, every character matches immediately.
## 7. Attempts and Mistakes
- First I tried to iterate through t, check if the current character is anywhere inside `s`, and if so, append it to a new string. At the end, check if `s == new_string`. The flaw here
is that I lost the order and counted tracking. If `s = "abc"` and `t = "aabc"`, my code sees the first 'a' (it's in `s`), appends it. It sees the second 'a' (it's in `s`), appends it again.
 The new string becomes "aa...", which will never equal "abc". I need to match the exact next expected character of `s`, not just any character that exists in `s`.
- On my brute force solution, I was first attempting to loop over `s` and try to find characters in `t` which makes me lose the "order" requirement.


