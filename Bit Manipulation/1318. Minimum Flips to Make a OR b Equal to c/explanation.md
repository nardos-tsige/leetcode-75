# 1318. Minimum Flips to Make a OR b Equal to c
- Difficulty: Medium
- Topic: Bit Manipulation

## 1. Problem in My Own Words
- We are given three positive integers a, b, and c. We can flip any bit (0 to 1 or 1 to 0) in a or b. We need to find the minimum number of bit flips required so that (a | b) equals c.

**2. Key Idea / Pattern
Optimized: Bit-by-Bit Simulation

- Since bitwise OR operates independently on each bit position, we can check each of the 32 bits from right to left. For each position, we look at the corresponding bits of a, b, and c, and count the minimum flips needed to satisfy the OR condition.

## 3. Step-by-Step Approach
1, Initialize flips = 0.
2, Loop i from 0 to 31.
3, Extract bit_a = (a >> i) & 1, bit_b = (b >> i) & 1, bit_c = (c >> i) & 1.
4, If bit_c == 0, both bit_a and bit_b must be 0, so add bit_a + bit_b to flips.
5, If bit_c == 1, at least one of bit_a or bit_b must be 1. If both are 0, add 1 to flips.
6, Return flips.

## 4. Walkthrough on an Example
- Input: a = 2, b = 6, c = 5

- Bit 0: a=0, b=0, c=1 -> add 1 (total 1).
- Bit 1: a=1, b=1, c=0 -> add 2 (total 3).
- Bit 2: a=0, b=1, c=1 -> already 1, add 0.
- Bit 3: a=0, b=0, c=0 -> already 0, add 0.
- Return 3.

## 5. Complexity
- Time: `O(1)`. We always iterate over 32 bits regardless of input size.
- Space: `O(1)`. Only a few integer variables are used.

## 6. Edge Cases
- a, b, c all zero: returns 0.
- a and b have 1s where c has 0s: needs 2 flips per such bit (both must be flipped to 0).
- c has 1 where both a and b are 0: needs 1 flip per such bit.
- Bits beyond the 32nd bit: all inputs are positive 32-bit integers, so 32 iterations cover everything.

## 7. Attempts and Mistakes
- I made a mistake looping only up to the bit length of c or a, missing higher bits in b that need to be turned off if c has no 1 there.
