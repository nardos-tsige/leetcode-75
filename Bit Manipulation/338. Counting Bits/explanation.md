# 338. Counting Bits
- Difficulty: Easy
- Topic: Bit Manipulation
## 1. Problem in My Own Words
- Given an integer `n`, we need to return an array of length n + 1 where `ans[i]` is the number of 1 bits in the binary representation of i.

## 2. Key Idea / Pattern
Optimized: Dynamic Programming + Bit Manipulation

- Every number i can be reduced to a smaller number we've already solved by shifting right by 1 bit (i >> 1). The right-shifted number has all the same 1 bits except possibly the last bit. So, countBits(i) = countBits(i >> 1) + (i & 1).

## 3. Step-by-Step Approach
1, Initialize ans array of length n + 1 filled with zeros.
2, Loop i from 1 to n inclusive.
3, Compute `ans[i]` = `ans[i >> 1] + (i & 1)`, reusing previously computed values.
4, Return ans.

## 4. Walkthrough on an Example
- Input: n = 5
- i=1: ans[0] + (1&1) = 0 + 1 = 1
- i=2: ans[1] + (2&1) = 1 + 0 = 1
- i=3: ans[1] + (3&1) = 1 + 1 = 2
- i=4: ans[2] + (4&1) = 1 + 0 = 1
- i=5: ans[2] + (5&1) = 1 + 1 = 2
- Result: `[0, 1, 1, 2, 1, 2]`.

## 5. Complexity
- Time: `O(n)`. One constant-time calculation per index from 1 to n.
- Space: `O(1)` extra space (not counting the output array of size n + 1).

## 6. Edge Cases
- n = 0: loop doesn't run, returns [0].
- n = 1: returns [0, 1].
- Powers of 2 (1, 2, 4, 8...): ans[i >> 1] is 1, i & 1 is 0, so count is always 1.
- Odd numbers: adds 1 for the trailing bit.

## 7. Attempts and Mistakes
- When I tried this problem at first, my instinct was to loop from 0 to n and count bits for each number using a while loop with bit shifting, which takes `O(n log n)` time. To optimize to `O(n)`, I used the recurrence `ans[i] = ans[i >> 1] + (i & 1)`. 
