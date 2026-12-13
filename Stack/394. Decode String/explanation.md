# 394. Decode String
- Difficulty: Medium
- Topic: Stack

**1. Problem in My Own Words**
- We are given an encoded string where numbers inside brackets tell us how many times to repeat the string inside the brackets. For example, `3[a]` becomes `aaa`. The brackets can be nested, like `2[3[a]]`, so we have to decode the innermost brackets first and work our way out.

**2. Key Idea / Pattern**
**Optimized: **Stack

- Nested structures are a perfect use case for a Stack. We process the string character by character. We keep track of the current number and the current string we are building. When we hit an opening bracket `[`, we push our current string and number onto the stack and start fresh. When we hit a closing bracket `]`, we pop the previous progress off the stack, multiply our current string by the number, and append it to the previous string.

**3. Step-by-Step Approach**
1, Initialize an empty stack, a `current_num` to 0, and a `current_str` to "".
2, Loop through each character in the string.
3, If the character is a digit, build the number (`current_num = current_num * 10 + int(char)`).
4, If the character is `[`, push a tuple of `(current_str, current_num)` onto the stack. Reset `current_str` and `current_num`.
5, If the character is `]`, pop the `prev_str` and `num` from the stack. Update `current_str` to `prev_str + (current_str * num)`.
6, If the character is a letter, just append it to `current_str`. Return `current_str` at the end.

**4. Walkthrough on an Example**
- **Input: **`s = "3[a]2[bc]"`

Read '3': current_num = 3.
Read '[': Push ("", 3) to stack. Reset current_str = "", current_num = 0.
Read 'a': current_str = "a".
Read ']': Pop ("", 3). current_str = "" + ("a" * 3) = "aaa".
Read '2': current_num = 2.
Read '[': Push ("aaa", 2) to stack. Reset current_str = "", current_num = 0.
Read 'b', 'c': current_str = "bc".
Read ']': Pop ("aaa", 2). current_str = "aaa" + ("bc" * 2) = "aaabcbc".

Return "aaabcbc".

**5. Complexity**
- **Time: **`O(n)`. We iterate through the string exactly once. Stack operations and string concatenations take O(1) on average (though Python strings are immutable, building them efficiently inside the stack avoids O(n²) behavior).
- **Space: **`O(n)`. In the worst case (a deeply nested string), the stack will hold up to O(n) elements.

**6. Edge Cases**
- No brackets: `"abc"`, the loop just appends every character to current_str, returns "abc".
- Nested brackets: `"2[3[a]]"`, the stack handles the nesting perfectly, returns "aaaaaa".
- Multi-digit numbers: `"12[a]"`, the current_num logic correctly builds 12 before hitting the bracket.
- Empty brackets: `"3[]"`, returns `""`.

**7. Attempts and Mistakes**
- When I first looked at this problem, my instinct was to manually find the innermost brackets using string slicing, multiply the contents, and replace them. While this logic is correct, string slicing creates new strings in memory every single time, resulting in an `O(n²)` time complexity.
