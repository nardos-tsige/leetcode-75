# 1768. Merge Strings Alternately

- Difficulty: Easy
- Topic: String

## 1. Problem in My Own Words
- Given two string words <code>word1</code> and <code>word1</code>. Merge the strings letters in alternating order starting with word1. If one of the strings is longer than the other one, add the additional letters on the
  end of the final merged string.
## 2. Key Idea / Pattern
**Brute force Pattern:** Iterating linearly - starting two index(i=0 and j=0) for the two strings but starting on from <code>word1</code>, then iterating through both of the strings alternatively, and once 
one of the strings is completed - continuing and appending the rest of the letters from the other string.
**Why it fits:** Even if it's brute force solution, i.e. iterating linearly through both stings alternatively until we are run out of characters, it perfectly works and passes both test cases.
**Why it may not be optimal:** At the start of the code, new string needs to be created(this is because python strings are immutable, i.e. they can't be modified in place). As the result grows, repeated copying 
can cause considerable overhead. In the worst case, repeated concatenation takes O((n+m)²) time.

**Optimized Pattern:** Iterating linearly - but this time we need to use an empty list <code>result</code> to store the merged characters efficiently without repeatedly creating new strings. Instead of using 3 loops, we 
calculate the maximum of the length of the 2 strings and iterate using 1 loop until we hit the maximum of the max length.
**Why it fits:** We avoided repeatedly rebuilding the entire accumulated string."".join(result) combines all characters into one string efficiently at the end.

## 3. Step-by-Step Approach
**Brute force Pattern:**
1. First, we initialize an empty string called result to store the merged characters.
2. We use two index variables, i and j, to track the current positions in word1 and word2.
3. A while loop alternately appends one character from each string until one of them runs out of characters.
4. Two additional while loops append any remaining characters from the longer string to ensure no characters are lost.
5. Finally, we return result, which contains both strings merged in alternating order.

**Optimized Pattern: **
1. First, we create an empty list called result to store the merged characters efficiently without repeatedly creating new strings.
2. We calculate the lengths of both strings and use max(n, m) to loop through the longest string.
3. At each index, we append a character from word1 if that index exists.
4. Then, we append a character from word2 if that index exists, ensuring alternating order while handling unequal string lengths.
5. Finally, we use "".join(result) to combine all collected characters into one string and return the merged result.


## 4. Walkthrough on an Example

**Input:** `word1 = "abc"`, `word2 = "pq"`

- Initialize `result = ""`, `i = 0`, and `j = 0`.
- Append `word1[0] = "a"` and `word2[0] = "p"` → `result = "ap"`.
- Append `word1[1] = "b"` and `word2[1] = "q"` → `result = "apbq"`.
- `word2` is exhausted, so append the remaining character `"c"` from `word1`.
- Return `"apbqc"`.

## 5. Complexity

- **Time:** O((n + m)²) in the worst case due to repeated string concatenation.
- **Space:** O(n + m) for the resulting string.

## 6. Edge Cases

- **Both strings have equal lengths:** Characters are merged alternately until both finish.
- **First string is longer:** Remaining characters of `word1` are appended.
- **Second string is longer:** Remaining characters of `word2` are appended.
- **One string is empty:** The other string is returned unchanged.
- **Both strings are empty:** Returns an empty string.
## 7. Attempts and Mistakes
- Since both attempts worked properly, No mistakes for this case.
