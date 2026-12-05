class Solution:
    def maxArea(self, height: list[int]) -> int:
        max_water = 0
        n = len(height)
        for i in range(n):
            for j in range(i + 1, n):
                #area = width * min_height
                current_area = (j - i) * min(height[i], height[j])
                max_water = max(max_water, current_area)
        return max_water
