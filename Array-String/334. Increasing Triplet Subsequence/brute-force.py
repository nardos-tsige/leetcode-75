class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        n = len(nums)
        for i in range(n - 2):
            for j in range(i + 1, n - 1):
                if nums[j] > nums[i]:
                    for k in range(j + 1, n):
                        if nums[k] > nums[j]:
                            return True
        return False
