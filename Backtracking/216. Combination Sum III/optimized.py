class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        res = []
        path = []
        def backtrack(start, remaining, slots):
            if slots == 0:
                if remaining == 0:
                    res.append(path[:])
                return
            if remaining <= 0:
                return
            for num in range(start, 10):
                if num > remaining:
                    break
                path.append(num)
                backtrack(num + 1, remaining - num, slots - 1)
                path.pop()
        backtrack(1, n, k)
        return res
