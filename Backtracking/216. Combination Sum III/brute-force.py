from itertools import combinations
class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        res = []
        for comb in combinations(range(1, 10), k):
            if sum(comb) == n:
                res.append(list(comb))
        return res
