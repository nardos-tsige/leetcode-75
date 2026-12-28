# 216. Combination Sum III
- Difficulty: Medium
- Topic: Array, Backtracking

## 1. Problem in My Own Words
- We need to find all combinations of exactly k distinct numbers from 1 to 9 that sum up to n. Each number can be used at most once, and the combinations should have no duplicates.

## 2. Key Idea / Pattern
Optimized: Backtracking with Pruning

- We build combinations in increasing order so we never pick the same number twice or create duplicate permutations. At each step, we pick a number starting from `start`, subtract it from the remaining sum, and decrease the number of slots left. We prune whenever the remaining sum goes negative or when the next candidate exceeds the remaining sum.

## 3. Step-by-Step Approach
1, Initialize result list res and current path list.
2, Define backtrack(start, remaining, slots).
3, If slots == 0: if remaining == 0, append a copy of path to res; return.
4, If remaining <= 0: return.
5, Loop num from start to 9. If num > remaining, break. Append num to path, recurse with (num + 1, remaining - num, slots - 1), then pop num.
6, Call backtrack(1, n, k) and return res.

## 4. Walkthrough on an Example
- Input: k = 3, n = 7
- Pick 1 -> pick 2 -> pick 4 (sum 7, 3 slots filled) -> add [1, 2, 4].
- Other branches exceed remaining sum or run out of slots.
- Return `[[1, 2, 4]]`.

## 5. Complexity
- Time: `O(C(9, k) * k)`. At most 2^9 = 512 states, very small constant bound.
Space: `O(k)` for recursion stack and path buffer (excluding output).

## 6. Edge Cases
- n too small (e.g., k=3, n=5): minimum sum 1+2+3=6 > 5, returns [].
- n too large (e.g., k=3, n=25): max sum 7+8+9=24 < 25, returns [].
- k = 1 or k = 9: works correctly.
- Duplicate numbers: prevented by passing num + 1 as the new start.

## 7. Attempts and Mistakes
- When I first looked at this problem, my instinct was either to generate all combinations with itertools and filter by sum, or to write backtracking without a `start` pointer. Without passing `num + 1`, the same number could be used repeatedly or produce duplicate permutations like `[1, 2, 4]` and `[4, 2, 1]`. To fix both, I used increasing-order backtracking with `num + 1` and added pruning when `num > remaining` to avoid useless recursion.
