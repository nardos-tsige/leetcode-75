class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        max_candies = max(candies)
        result = []
        #compare each kid to the max
        for kid_candies in candies:
            if kid_candies + extraCandies >= max_candies:
                result.append(True)
            else:
                result.append(False)
        return result
