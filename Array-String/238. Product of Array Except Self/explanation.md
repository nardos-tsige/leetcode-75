## 238. Product of Array Except Self
- Difficulty: Medium
- Topic: Array, Prefix Sum
# 1. Problem in My Own Words
- We are given an array of integers, `nums`. For every index `i`, we need to calculate the product of all the numbers in the array 
except that number at `nums[i]`. We must return these products in a new array. The strict rules are that we must solve this in `O(n)` 
time and we are not allowed to use the division operation.
# 2. Key Idea / Pattern
**Optimized:** Prefix and Suffix Products
- Instead of multiplying everything and dividing by the current number(which is forbidden and given us as a constriant), we can think of the answer for any index `i` as the product of everything to its left multiplied by the product
 of everything to its right. We can do a left-to-right pass to calculate the left products, and then a right-to-left pass to multiply in the right products.
# 3. Step-by-Step Approach
1, Initialize an `answer` array of the same length as `nums`, filled with 1s.
2, Initialize a variable `left_product = 1`. Loop from left to right (index 0 to n-1).
3, Set `answer[i] = left_product`, then update `left_product *= nums[i]`. (Now `answer[i]` contains the product of everything to the left of `i`).
4, Initialize a variable `right_product = 1`. Loop from right to left (index n-1 down to 0).
5, Multiply `answer[i]` by `right_product`, then update `right_product *= nums[i]`. Return answer.
# 4. Walkthrough on an Example
**Input:** nums = [1, 2, 3, 4]
- Initialize answer = [1, 1, 1, 1].
- Left Pass:
i = 0: answer[0] = 1. left_product = 1 * 1 = 1.
i = 1: answer[1] = 1. left_product = 1 * 2 = 2.
i = 2: answer[2] = 2. left_product = 2 * 3 = 6.
i = 3: answer[3] = 6. left_product = 6 * 4 = 24.
(Current answer: [1, 1, 2, 6])
- Right Pass:
i = 3: answer[3] = 6 * 1 = 6. right_product = 1 * 4 = 4.
i = 2: answer[2] = 2 * 4 = 8. right_product = 4 * 3 = 12.
i = 1: answer[1] = 1 * 12 = 12. right_product = 12 * 2 = 24.
i = 0: answer[0] = 1 * 24 = 24. right_product = 24 * 1 = 24.

- Final answer: [24, 12, 8, 6].
# 5. Complexity
- **Time: O(n)**. We iterate through the array exactly twice(once left, once right).
- **Space:** O(1) extra space.
# 6. Edge Cases
- Array contains a zero: [0, 1, 2, 3], the prefix/suffix logic naturally handles zeros without crashing (unlike division).
- Array contains multiple zeros: [0, 0, 1], the output will correctly be [0, 0, 0] because every product will include at least one zero.
- Length of array is 2: [2, 3], returns [3, 2], logic holds perfectly.
- Negative numbers: [-1, 1, 0, -3, 3], handles the sign flips correctly as long as we multiply normally.
# 7. Attempts and Mistakes
- I was attempting a brute-force approach with nested loops, which calculates the product from scratch for every 
single index. This gives the correct answer but is `O(n²)` time, causing a Time Limit Exceeded error.
