# 1071. Greatest Common Divisor of Strings
- Difficulty: Easy
- Topic: String

## 1. Problem in My Own Words
- Given two strings `t` and `s`. We say `t` divides `s` if `t` is made of `s`(concatenated one or more time(`t` = `s` + `s` + `s`... + `s` + `s` + `s`). Return the largest string `x` such that `x`
divides both str1 and str2.
## 2. Key Idea / Pattern
**Why it fits: ** math.gcd() - Uses mathematical GCD to directly determine the maximum possible prefix length.
**Why it fits: ** Euclidean Algorithm - Calculating the length of each strings. After extracting the length, divide the length of `t` by `s` then, replace the larger number(length of `s`) with the smaller number and the 
smaller number(length of `s`) with the remainder. Repeat the process until the remainder is zero. The final GCD determines the length of the largest possible common repeating substring, allowing us to extract the answer 
using a prefix of that length.

## 3. Step-by-Step Approach
**math.gcd(): **
1. First, check whether str1 + str2 equals str2 + str1; if they differ, the strings don't share a common repeating pattern, so return "".
2. Calculate the lengths of both strings and use the Euclidean Algorithm to find their Greatest Common Divisor (GCD).
3. The GCD gives the length of the largest possible common divisor string.
4. Extract the prefix of str1 using the calculated GCD as its length.
5. Return the extracted prefix, which is the largest string that can divide both input strings.

**Euclidean Algorithm: **
1. First, check whether concatenating str1 + str2 equals str2 + str1 to confirm both strings share a common repeating pattern; otherwise, return an empty string.
2. Initialize two variables with the lengths of the strings to calculate their Greatest Common Divisor (GCD).
3. Apply the Euclidean Algorithm by repeatedly replacing the larger length with the remainder until the remainder becomes zero.
4. The final GCD represents the length of the largest possible common divisor string, so extract that prefix from str1.
5. Return the extracted prefix as the largest string that can divide both input strings.


## 4. Walkthrough on an Example
**Euclidean Algorithm: **
**Input:** `str1 = "ABCABC"`, `str2 = "ABC"`
- Find the lengths of both strings: 6 and 3.
- Apply Euclidean Algorithm: 6 % 3 = 0.
- Since the remainder is 0, the GCD is 3.
- Extract the first 3 characters from str1: "ABC".
- Return "ABC" as the largest common divisor string.

**math.gcd(): **
**Input: ** str1 = "ABCABC", str2 = "ABC"
- Check if str1 + str2 == str2 + str1. Since they match, a common repeating pattern exists.
- Find the lengths: 6 and 3.
- Calculate GCD of 6 and 3, which is 3.
- Extract the first 3 characters from str1, which is "ABC".
- Return "ABC" as the largest common divisor string.
## 5. Complexity

- **Time:** O(n + m), where n and m are the lengths of the strings.
- **Space:** O(n + m) due to string concatenation and slicing.

## 6. Edge Cases

- **Strings have different repeating patterns:** Return an empty string.
- **One string is empty:** Return an empty string.
- **Both strings are identical:** Return the entire string if it has a valid repeating pattern.
- **One string is a repetition of the other:** Return the shorter string if it divides the longer one.
- **Strings contain a single repeated character:** Return the largest common repeating sequence.
## 7. Attempts and Mistakes
- In my brute force trial, I tried possible prefixes from the longest to the shortest and checks whether each prefix can divide both strings. but since it repeatedly checks candidates, I optimized it using the above algorithms.
(the code is attached together with them)
