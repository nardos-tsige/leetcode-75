class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        n = len(cost)
        def dp(i):
            if i >= n:
                return 0
            return cost[i] + min(dp(i + 1), dp(i + 2))
        return min(dp(0), dp(1))
