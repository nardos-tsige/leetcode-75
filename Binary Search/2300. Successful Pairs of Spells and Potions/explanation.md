# 2300. Successful Pairs of Spells and Potions
- Difficulty: Medium
- Topic: Binary Search

## 1. Problem in My Own Words
We are given two positive integer arrays: spells and potions, and a target success. A pair is successful if spell * potion >= success. For each spell, we need to count how many potions form a successful pair with it and return the counts in an array.
## 2. Key Idea / Pattern
Optimized: Sorting + Binary Search

Checking every spell against every potion is O(n * m). If we sort the potions array first, then for each spell we just need to find the smallest potion required: needed = ceil(success / spell). Because potions is sorted, every potion from that index onward is valid. We use binary search to find that index in O(log m) time.

## 3. Step-by-Step Approach
1, Sort the potions array in ascending order.
2, Loop through each spell in spells.
3, Calculate the minimum potion strength needed: needed = (success + spell - 1) // spell.
4, Use binary search on potions to find the first index where potions[idx] >= needed.
5, The number of valid potions is len(potions) - idx. Append this to the result list and return it.

## 4. Walkthrough on an Example
- Input: `spells = [5, 1, 3], potions = [1, 2, 3, 4, 5], success = 7`

- Sort potions: [1, 2, 3, 4, 5].
- Spell 5: needed = ceil(7/5) = 2. First potion >= 2 is at index 1. Count = 5 - 1 = 4.
- Spell 1: needed = ceil(7/1) = 7. No potion >= 7. Index = 5. Count = 5 - 5 = 0.
- Spell 3: needed = ceil(7/3) = 3. First potion >= 3 is at index 2. Count = 5 - 2 = 3.

- Return [4, 0, 3].

## 5. Complexity
- Time: `O((n + m) log m)`. Sorting potions takes O(m log m), and n binary searches take `O(n log m)`.
- Space: `O(1)` extra space (excluding the output array), because we sort potions in place.

## 6. Edge Cases
- All pairs succeed: large success? No, small success -> all potions count for every spell.
- No pairs succeed: very large success -> all counts are 0.
- Single spell or single potion: binary search handles length 1 array properly.
- Exact match: spell * potion == success is valid because the condition is >=.

## 7. Attempts and Mistakes
**Mistakes:** When I first looked at this problem, my instinct was to use nested loops to test every spell against every potion, giving `O(n * m)` time and a Time Limit Exceeded error. I attached the code file, though.
