## 605. Can Place Flowers
- Difficulty: Easy
- Topic: Array, Greedy
# 1. Problem in My Own Words
- We have an array representing a flowerbed where `1` is a planted flower and `0` is an empty plot. Flowers cannot be planted next to each other. We need to figure out if we can plant `n` new flowers in the empty plots without violating the adjacency rule.

# 2. Key Idea / Pattern
*Optimized:* Greedy Scan with Early Exit
 - Instead of trying to find pairs of empty spots, we can just walk through the array from left to right. Whenever
we see an empty plot (0), we check if its left and right neighbors are also empty (or if it's at the edge of the array). If it's safe, we
plant a flower right there (change 0 to 1), reduce n by 1, and continue. The "optimized" part comes from stopping the loop immediately once n reaches 0.
# 3. Step-by-Step Approach
1, If `n == 0`, immediately return `True`(no flowers to plant).
2, Loop through the array with an index `i`.
3, Check if the current plot is empty (`flowerbed[i] == 0`).
4, Use short-circuit logic to check boundaries: `left_empty = (i == 0)` or `(flowerbed[i - 1] == 0)` and `right_empty = (i == len - 1)` or `(flowerbed[i + 1] == 0)`.
5, If both `left_empty` and `right_empty` are true, plant the flower (`flowerbed[i] = 1`), decrement `n`, and if `n == 0`, return `True` early. If the loop finishes without returning, return `False`.
 - The Brute Force follows the exact same 5 steps, but it doesn't have the early exit if n == 0: return True inside the loop, and it uses bulky if/elif blocks to check the boundaries instead of one-line logic. It has to scan the entire array every time
 - # 4. Walkthrough on an Example
**Input: **`flowerbed = [1, 0, 0, 0, 1]`, `n = 1`

i = 0: value is 1 (flower exists). Skip.

i = 1: value is 0. Left is flowerbed[0] (which is 1). left_empty is False. Skip.

i = 2: value is 0. Left is flowerbed[1] (which is 0). left_empty is True. Right is flowerbed[3] (which is 0). right_empty is True.

Plant it! `flowerbed[2] = 1`. n becomes 0.

Since `n == 0`, return `True` immediately.

Output: `True`.
# 6. Edge Cases
- Empty flowerbed or length 1: `[0]`, n=1. i=0 is both the start and the end, so it's valid to plant.
- Flowerbed starts with zeros: `[0, 0, 1]`, n=1. The left check for i=0 is automatically true.
- Flowerbed ends with zeros: `[1, 0, 0]`, n=1. The right check for the last index is automatically true.
- n is 0: The problem asks to plant 0 flowers, returns True instantly.
- No empty adjacent plots: `[1, 0, 1, 0, 1]`, `n=1`. Fails because every 0 touches a 1.
# 7. Attempts and Mistakes
 - When I first started coding this, my "brute force" instinct was to use bulky `if/elif` statements to check the left and right neighbors, making the code very long and hard to read. Also, my brute force didn't stop early—it scanned the entire array even after planting all the flowers
