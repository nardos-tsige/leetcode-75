## 345. Reverse Vowels of a String
- Difficulty: Easy
- Topic: String, Two Pointers
## 1. Problem in My Own Words
Given a string `s`, the string may contain both upper and lower characters. What we should do is returning the string after we reversed only all the vowels found in it.

## 2. Key Idea / Pattern
**Brute force pattern: ** Iterating linearly(collect, reverse, reinsert) - iterating through the whole string, collecting only vowels, reversing them, and reinserting everything over again using the reversed string and the previous string.
**Optimized pattern: ** Two Pointer - The pattern called two pointer because it uses two pointers initialized one from the start of the string and the other from the end of the same sting.
Once the two strings stand on vowels they swap each other. If not (if they stand on the consonant letters), they keep adding 1 index until they find one(and then, swap). 

## 3. Step-by-Step Approach
** Brute Force: collect, reverse, reinsert**
1. Define the vowel set. Create a set containing `a, e, i, o, u` in both lowercase and uppercase so lookups are O(1).
2. Collect the vowels in order. Walk through the string once and append every character that's a vowel to a separate list. This list preserves the original left-to-right order of vowels.
3. Reverse the collected vowels. Flip the vowel list around, now the first vowel in the original string is the last in this list, and vice versa.
4. Reinsert while rebuilding the string. Walk through the original string a second time with an index into the reversed vowel list. If the current character is a vowel, take the next item from the reversed list; otherwise copy the consonant as is.
5. Join and return. Combine the rebuilt characters into a single string and return it.
**Optimized: Two Pointers**
1. Convert and set up pointers. Turn the string into a list of characters (Python strings are immutable), then place `left` at index 0 and `right` at the last index. Keep the same vowel set from before.
2. Advance `left` to the next vowel. While `left < right` and `chars[left]` is not a vowel, increment `left`.
3. Retreat `right` to the previous vowel. While `left < right` and `chars[right]` is not a vowel, decrement `right`.
4. Swap and step inward. Swap `chars[left]` and `chars[right]`, then do `left` += 1 and `right` -= 1.
5. Repeat until pointers cross. Loop back to step 2 while `left` < `right`. Once they meet or cross, join the list into a string and return.

## 4. Walkthrough on an Example
**Brute force: **
**Input: s = "hello"**
- Initialize vowels = {a, e, i, o, u, A, E, I, O, U}.
- Collect vowels in order: 'e' and 'o' → vowel_list = ["e", "o"].
- Reverse vowel_list → ["o", "e"].
- Initialize result = [], idx = 0.
- 's'[0] = 'h' is not a vowel → append 'h' → result = ["h"].
- 's'[1] = 'e' is a vowel → append vowel_list[0] = 'o', idx = 1 → result = ["h", "o"].
- 's'[2] = 'l' is not a vowel → append 'l' → result = ["h", "o", "l"].
- 's'[3] = 'l' is not a vowel → append 'l' → result = ["h", "o", "l", "l"].
- 's'[4] = 'o' is a vowel → append vowel_list[1] = 'e', idx = 2 → result = ["h", "o", "l", "l", "e"].
- Return "holle".

**Optimized: Two Pointer**
**Input: s = "leetcode"**
- Initialize chars = ['l','e','e','t','c','o','d','e'], left = 0, right = 7.

- Iteration 1:
chars[left] = 'l' is not a vowel → left = 1.
chars[left] = 'e' is a vowel → stop advancing left.
chars[right] = 'e' is a vowel → right stays at 7.
Swap chars[1] and chars[7] → chars = ['l','e','e','t','c','o','d','e'] (both 'e', no visible change).
left = 2, right = 6.

- Iteration 2:
chars[left] = 'e' is a vowel → left stays at 2.
chars[right] = 'd' is not a vowel → right = 5.
chars[right] = 'o' is a vowel → stop retreating right.
Swap chars[2] and chars[5] → chars = ['l','e','o','t','c','e','d','e'].
left = 3, right = 4.

- Iteration 3:
chars[left] = 't' is not a vowel → left = 4.
chars[left] = 'c' is not a vowel → left = 5.
Now left (5) > right (4), inner loop stops.
left >= right → outer loop ends.

- Return "leotcede".
## 5. Complexity
**Brute force: **
  - Time: O(n). Three linear passes, one to collect vowels, one to reverse the(at most n) vowel list, one to rebuild the string. Reversing a list is O(k) where k ≤ n, so overall O(n).
  - Space: O(n). The vowel list holds up to n characters, and the result list holds n characters. Total auxiliary space is O(n).
**Optimized: **
- Time: O(n). Each pointer moves strictly inward and never revisits a position, so the total number of pointer steps across the whole loop is at most n. Each step is O(1) work.
- Space: O(n) in Python, O(1) extra in principle. The list(s) conversion takes O(n) because Python strings are immutable .i.e, we can't swap characters in place on a str. The pointer
logic itself uses only two integer variables, so the algorithmic extra space is O(1). In C++ (string is mutable) or Java (char[]), we would get true O(1) extra space.
## 6. Edge Cases
- Empty string: Returns `""`, pointers never enter the loop.
- Single character: Returns the same character, `left` == `right`, no swap happens.
- No vowels: String is returned unchanged, pointers scan past each other without swapping.
- All vowels: Behaves like a plain string reversal.
- Uppercase vowels: Must include `A, E, I, O, U` in the vowel set, otherwise they're treated as consonants.
- Odd number of vowels: The middle vowel stays in place, pointers meet on it and the loop exits before swapping with itself.
- One vowel only: Nothing to swap with, string is returned unchanged.
- Non-alphabetic characters(digits, spaces, punctuation): Treated as consonants, skipped over, never swapped
## 7. Attempts and Mistakes
**Attempts: ** 
- When i first start to work on the problem, unfortunately, i forgot to add uppercase vowel letters to the set. So, the algorithm ignored the uppercase letters which makes my answer to be
  different from the output they gave there.
- During my trial code writing session for the two pointers algorithm, after i found both vowels and swap them i forgot to move the pointers forward.


