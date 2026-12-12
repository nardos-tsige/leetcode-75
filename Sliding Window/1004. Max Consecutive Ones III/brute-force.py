class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        max_len = 0
        for i in range(len(nums)):
            zeros_count = 0
            for j in range(i, len(nums)):
                if nums[j] == 0:
                    zeros_count += 1
                if zeros_count <= k:
                    max_len = max(max_len, j - i + 1)
                else:
                    break
        return max_len
