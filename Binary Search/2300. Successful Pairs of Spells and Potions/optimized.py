class Solution:
    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:
        potions.sort()
        m = len(potions)
        res = []
        for spell in spells:
            needed = (success + spell - 1) // spell
            left = 0
            right = m
            while left < right:
                mid = (left + right) // 2
                if potions[mid] >= needed:
                    right = mid
                else:
                    left = mid + 1
            res.append(m - left)
        return res
