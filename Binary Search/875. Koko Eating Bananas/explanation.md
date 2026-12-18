# 875. Koko Eating Bananas
- Difficulty: Medium
- Topic: Binary Search

## 1. Problem in My Own Words
- Koko has piles of bananas and `h` hours. She eats at a constant speed k bananas per hour. If a pile has fewer than k bananas, she finishes it and stops for that hour. We need to find the minimum integer speed k so she finishes all piles within h hours.

**2. Key Idea / Pattern**
Optimized: Binary Search on Answer

- The required hours is monotonic with respect to speed: higher speed needs fewer hours. So we can binary search the answer k in the range [1, max(piles)]. For each candidate speed mid, we calculate the total hours needed as sum(ceil(pile / mid)).

## 3. Step-by-Step Approach
1, Set low = 1 and high = max(piles).
2, While low < high, calculate mid = (low + high) // 2.
3, Calculate total hours using (pile + mid - 1) // mid for each pile.
4, If total hours <= h, mid is valid, so try a slower speed: high = mid.
5, Otherwise, mid is too slow, so increase speed: low = mid + 1. Return low.

## 4. Walkthrough on an Example
Input: `piles = [3, 6, 7, 11], h = 8`

- low = 1, high = 11.
- mid = 6: hours = 6 <= 8 -> high = 6.
- mid = 3: hours = 10 > 8 -> low = 4.
- mid = 5: hours = 8 <= 8 -> high = 5.
- mid = 4: hours = 8 <= 8 -> high = 4.
- low == high == 4. Return 4.

## 5. Complexity
- Time: `O(n log m)`, where n is the number of piles and m is the max pile size.
- Space: `O(1)`.

## 6. Edge Cases
- h equals number of piles: must eat each pile in 1 hour, returns max(piles).
- h is very large: can eat at speed 1, returns 1.
- Single pile: just returns ceil(pile / h).

## 7. Attempts and Mistakes
- At first I used standard division instead of ceiling division; (pile + mid - 1) // mid correctly computes ceil(pile / mid) without floating point issues.
