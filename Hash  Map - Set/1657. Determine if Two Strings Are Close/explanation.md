# 1657. Determine if Two Strings Are Close
- Difficulty: Medium
- Topic: Hash Table, String, Sorting

**1. Problem in My Own Words**
- We are given two strings, `word1` and `word2`. We can swap any characters within a string, or swap all instances of one character with another existing character. What we need to find is whether we can make the strings identical using these operations.

**2. Key Idea / Pattern**
- **Optimized:** Frequency Counting + Sets

- Because we can swap characters freely, the original order of the strings doesn't matter. Because we can swap character values, the specific letters don't matter either. The two rules to check here are: 
1. Both strings must contain the exact same unique letters(otherwise, you can't swap one to the other). 
2. If you count how many times each letter appears, the lists of frequencies must match (just assigned to different letters).

**3. Step-by-Step Approach**
1, Check if the lengths of the strings are different. If so, return false immediately.
2, Create a frequency map (using a dictionary or Counter) for both strings.
3, Check if the set of characters in the first string equals the set of characters in the second string. If not, return false.
4, Extract the frequencies from both maps and sort them.
5, Compare the sorted frequency lists. If they are identical, return true. Otherwise, return false.

**4. Walkthrough on an Example**
- **Input:** `word1 = "cabbba", word2 = "abbccc"`

Lengths of both strings are both 6.
Character sets for both are `{'a', 'b', 'c'}`.
Frequencies for word1: a:2, b:3, c:1. Sorted frequencies: `[1, 2, 3]`.
Frequencies for word2: a:1, b:2, c:3. Sorted frequencies: `[1, 2, 3]`.
The sets match, and the sorted frequencies match. Return True.

**5. Complexity**
- **Time: **`O(n log n)`. Counting frequencies takes O(n) time. Sorting the frequency lists takes O(k log k) time, where k is the number of unique characters (max 26). Overall time is dominated by the input length, so it's O(n).
- **Space: **`O(k)`. The dictionaries store at most 26 characters, which is O(1) space.

**6. Edge Cases**
- Lengths are different: "a", "aa", immediately returns false.
- Different characters: "abc", "def", sets don't match, returns false.
- Same characters, different counts: "abc", "aabc", lengths are different so it returns false.
- Same character set, same frequencies, but swapped: "aab", "abb", frequencies are [2, 1] for both, sets are the same, returns true.

**7. Attempts and Mistakes**
- When I first looked at this problem, I thought about simulating the operations. I tried to manually count the occurrences using nested loops, which was slow and clunky. I also made the mistake of only checking the frequency lists without checking the character sets. If word1 is "ab" and word2 is "cd", they both have frequencies `[1, 1]`, but they don't share the same characters, so they can't be transformed into each other.
