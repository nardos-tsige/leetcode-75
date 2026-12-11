# 1207. Unique Number of Occurrences
- Difficulty: Easy
- Topic: Array, Hash Table

## 1. Problem in My Own Words
- We are given an array of integers, `arr`. We need to count how many times each number appears in the array. If every single number has a different occurrence count, we return `True`. If two or more numbers appear the same number of times, we return `False`.

## 2. Key Idea / Pattern
**Optimized:** Hash Map + Set

- We can use a dictionary (Hash Map) to count how many times each number appears. Then, we take all those counts and put them into a Set. Because a Set automatically removes duplicates, if the length of the Set is the same as the number of unique numbers in the dictionary, it means all the counts were unique.

## 3. Step-by-Step Approach
1, Initialize an empty dictionary to store the counts of each number.
2, Loop through the array. If the number is already in the dictionary, increment its count. Otherwise, add it with a count of 1.
3, Extract all the counts from the dictionary into a list.
4, Convert that list of counts into a set to remove any duplicate frequencies.
5, Check if the length of the list of counts equals the length of the set of counts. Return true if they match, false otherwise.

## 4. Walkthrough on an Example
- **Input: ** `arr = [1, 2, 2, 1, 1, 3]`

Count frequencies: 1 appears 3 times, 2 appears 2 times, 3 appears 1 time.
Counts dictionary: `{1: 3, 2: 2, 3: 1}`.
Extract frequencies into a list: `[3, 2, 1]`.
Convert frequencies to a set: `{3, 2, 1}`.
Length of list is 3. Length of set is 3. 
They are equal, so return `True`.

## 5. Complexity
- **Time: **`O(n)`. We iterate through the array once to count frequencies, which takes `O(n)` time. Extracting the values and creating a set takes `O(k)` time, where k is the number of unique elements (k <= n).
- **Space: **`O(n)`. The dictionary can store up to n unique elements, and the set can store up to n frequencies.

**6. Edge Cases**
- Only one unique number: `[5, 5, 5]`, the count is {5: 3}, frequencies are `[3]`, set is `{3}`, lengths match, returns true.
- All unique numbers: `[1, 2, 3]`, counts are `{1: 1, 2: 1, 3: 1}`, frequencies are `[1, 1, 1]`, set is {1}, lengths don't match, returns false.
- Empty array: `[]`, the dictionary is empty, lengths match, returns true (though usually input is non-empty).

## 7. Attempts and Mistakes
- When I first looked at this problem, my instinct was to just put the array into a set and check if the length of the set was equal to the length of the array. I thought that if they were equal, it meant all numbers were unique. But this was a huge misunderstanding of the problem. The problem asks if the frequencies are unique, not the numbers themselves. 
