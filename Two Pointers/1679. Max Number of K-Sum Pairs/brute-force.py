class Solution:
    def maxOperations(self, nums: list[int], k: int) -> int:
        operations = 0
        while True:
            found_pair = False
            for i in range(len(nums)):
                for j in range(i + 1, len(nums)):
                    if nums[i] + nums[j] == k:
                        operations += 1
                        found_pair = True
                        nums.pop(j)
                        nums.pop(i)
                        break 
                
                if found_pair:
                    break 
            if not found_pair:
                break
        return operations
