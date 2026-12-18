class Solution:
    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:
        res = []
        for spell in spells:
            count = 0
            for potion in potions:
                if spell * potion >= success:
                    count += 1
            res.append(count)
        return res
