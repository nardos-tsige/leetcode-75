# 1431. Kids With the Greatest Number of Candies
- Difficulty: Easy
- Topic: Array
# 1. Problem in My Own Words
- We're given `n` kids with candies, and an integer array `candies`. Each `candies[i]` indicates the number of candies the `i-th` kid got. One extra variable is given, `extraCandies`- it
  reperesents the number of extra candies that we have. So, what's excepted from us is, to return a boolean array result of length `n`, where `result[i]` is `true` if, after giving the `ith` kid
  all the `extraCandies`, they will have the greatest number of candies among all the kids, or `false` otherwise.
# 2. Key Idea / Pattern
**Optimized pattern: ** Find Max Once, Then Compare
   - First and foremost, we're going to find the maximum candies from the given array. Then, we just simply creat an empty array, where we store our boolean values and we iterate through
     the elements of the array and compare it with the maximum we previously stated, and insert the boolean value accordingly.
# 3. Step-by-Step Approach
1, Find the maximum number of candies among all kids using the `max()` function.
2, Initialize an empty list `result` to store the boolean outcomes.
3, Loop through each kid's candy count in the `candies` array.
4, Check if adding `extraCandies` to the kid's current count is greater than or equal to the `max_candies`.
5, If it is, append `True` to `result`; otherwise, append `False`, and return the final list.

# 4. Walkthrough on an Example
**Input: ** `candies = [2, 3, 5, 1, 3]`, `extraCandies = 3`

- Find the max in the original array: max_candies = 5.
- Check Kid 0: 2 + 3 = 5. Is 5 >= 5? Yes → True.
- Check Kid 1: 3 + 3 = 6. Is 6 >= 5? Yes → True.
- Check Kid 2: 5 + 3 = 8. Is 8 >= 5? Yes → True.
- Check Kid 3: 1 + 3 = 4. Is 4 >= 5? No → False.
- Check Kid 4: 3 + 3 = 6. Is 6 >= 5? Yes → True.

`Result: [True, True, True, False, True]`.
# 5. Complexity
- **Time: ** `O(n)`, because we do one pass to find the max, and a second pass to build the result.
- **Space: ** `O(n)`
# 6. Edge Cases
- Only one kid: `[5]` — The max is 5, the kid gets extra, returns `[True]`.
- All kids have the same amount: `[4, 4, 4]` — They will all get True because they all start at the max.
- `extraCandies` is 0: The kids will only be `True` if they already have the max amount.
- Very large `extraCandies`: Every kid will return `True`
# 7. Attempts and Mistakes
- First i Wrote the code like if `kid_candies + extraCandies > max_candies`: instead of `>=`.
