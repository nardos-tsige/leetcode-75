## 443. String Compression
- Difficulty: Medium
- Topic: String, Two Pointers
# 1. Problem in My Own Words
- We are given an array of characters and need to compress consecutive repeating characters. For eg `["a", "a", "b"]` becomes `["a", "2", "b"]`. If a character only appears
  once, we just write the character. The tricky part is that we cannot return a new string or array, we must modify the original chars array in-place using only `O(1)` extra space,
  and then return the new length of the compressed array.
# 2. Key Idea / Pattern
**Optimized:** Two Pointers (or Group Start Index)
- First, We initialize two pointers. We use one pointer to read through the array and another pointer(or index) to overwrite the array with the compressed data. We keep track of where the current group of repeating characters started. As soon as we see a different character, we know the group has ended, so we write the character and its count to the front of the array.
# 3. Step-by-Step Approach
1, Initialize a `write` pointer to 0 to keep track of where to insert the next compressed character.
2, Initialize a `group_start` pointer to 0 to mark the beginning of the current group of identical characters.
3, Loop through the array with an index i. Check if `chars[i]` is the last character or if it's different from `chars[i + 1]`.
4, If it is different (the group has ended), write `chars[i]` to `chars[write]` and increment write.
5, Calculate the count of the group (`i - group_start + 1`). If the count is greater than 1, convert the count to a string, write each digit to `chars[write]`, and increment `write`. Finally, set `group_start = i + 1` to start tracking the next group.
# 4. Walkthrough on an Example
**Input:** `chars = ["a", "a", "b", "b", "c", "c", "c"]`
- Initialize: write = 0, group_start = 0.

Loop i = 0: chars[0] == chars[1] ('a' == 'a'). Group not finished. Continue.
Loop i = 1: chars[1] != chars[2] ('a' != 'b'). Group ends here.
Write 'a' to chars[0], write = 1.
Count = 1 - 0 + 1 = 2. Write '2' to chars[1], write = 2.
group_start = 2.

Loop i = 2: chars[2] == chars[3] ('b' == 'b'). Group not finished. Continue.
Loop i = 3: chars[3] != chars[4] ('b' != 'c'). Group ends here.
Write 'b' to chars[2], write = 3.
Count = 3 - 2 + 1 = 2. Write '2' to chars[3], write = 4.
group_start = 4.

Loop i = 4: chars[4] == chars[5] ('c' == 'c'). Continue.
Loop i = 5: chars[5] == chars[6] ('c' == 'c'). Continue.
Loop i = 6: i == len - 1 (Last character). Group ends here.
Write 'c' to chars[4], write = 5.
Count = 6 - 4 + 1 = 3. Write '3' to chars[5], write = 6.
group_start = 7.

- Return write (6). The array is now `["a", "2", "b", "2", "c", "3", ...]`.
# 5. Complexity
**Time:** `O(n)`. because we iterate through the array exactly once.
**Space:** `O(1)`. We only use integer variables (`write`, `group_start`, `i`, `count`), modifying the original array in place.

# 6. Edge Cases
- Only one character: `["a"]`, loop runs once on the last character, writes 'a', count is 1 (no digit written), returns 1.
- No repeating characters: `["a", "b", "c"]`, writes 'a', 'b', 'c' with no numbers, returns 3.
- All same characters: `["a", "a", "a", "a"]`, writes 'a' and '4', returns 2.
- Counts 10 or larger: `["a"] * 12`, writes 'a', '1', '2'. The string conversion handles multi-digit numbers perfectly.

# 7. Attempts and Mistakes
**Mistakes: ** When I first looked at this problem, I thought about using a counter to count the consecutive repeating letters and saving both the letter and the count into a brand new array. While this logic was perfectly correct, it violated the problem's strict rule to solve it in `O(1)` extra space.
