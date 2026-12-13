class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        max_len = 0
        for i in range(len(nums)):
            current_len = 0
            best_for_this_deletion = 0
            for j in range(len(nums)):
                if i == j:
                    continue
                if nums[j] == 1:
                    current_len += 1
                    best_for_this_deletion = max(best_for_this_deletion, current_len)
                else:
                    current_len = 0
            max_len = max(max_len, best_for_this_deletion)
        return max_len
