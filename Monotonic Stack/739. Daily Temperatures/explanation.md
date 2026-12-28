# 739. Daily Temperatures
- Difficulty: Medium
- Topic: Monotonic Stack

## 1. Problem in My Own Words
- We are given an array of daily temperatures, `temperatures`. For each day, we need to find how many days we must wait until a strictly warmer day occurs in the future. If no such day exists, we just simply return 0.

## 2. Key Idea / Pattern
Optimized: Monotonic Decreasing Stack

- We maintain a stack of indices of days that haven't found a warmer day yet. The temperatures at these indices are kept in decreasing order. When a new day's temperature arrives, it resolves all waiting days at the top of the stack that have a lower temperature.

## 3. Step-by-Step Approach
1, Initialize ans array of size n with all zeros, and an empty stack.
2, Loop through temperatures with index i and temperature temp.
3, While stack is not empty and temp > temperatures[stack[-1]]:
4, Pop the top index prev and set ans[prev] = i - prev.
5, Push current index i onto the stack.
6, After the loop, any indices left in the stack have no warmer future day and remain 0. Return ans.

## 4. Walkthrough on an Example
- Input: `temperatures = [73, 74, 75, 71, 69, 72, 76, 73]`

- i=0(73): stack=[0]
- i=1(74): pop 0, ans[0]=1, stack=[1]
- i=2(75): pop 1, ans[1]=1, stack=[2]
- i=3(71): stack=[2, 3]
- i=4(69): stack=[2, 3, 4]
- i=5(72): pop 4 (ans[4]=1), pop 3 (ans[3]=2), stack=[2, 5]
- i=6(76): pop 5 (ans[5]=1), pop 2 (ans[2]=4), stack=[6]
- i=7(73): stack=[6, 7]
- Return `[1, 1, 4, 2, 1, 1, 0, 0]`.

## 5. Complexity
- Time: `O(n)`. Each index is pushed and popped at most once.
- Space: `O(n)`. In the worst case(decreasing temperatures), the stack holds all n indices.

## 6. Edge Cases
- All decreasing temperatures: stack grows to n, all answers remain 0.
- All increasing temperatures: each day pops the previous day immediately, answers are all 1 except last is 0.
- Equal temperatures: strict inequality `>` ensures equal temperatures do not count as warmer, so they stay on the stack.
- Single day: returns [0].

## 7. Attempts and Mistakes
- When I first looked at this problem, my instinct was to use nested loops scanning forward for each day, giving `O(n²)` time and a Time Limit Exceeded error. To fix this, I used a monotonic decreasing stack. I attached the brute-force solution, though.
