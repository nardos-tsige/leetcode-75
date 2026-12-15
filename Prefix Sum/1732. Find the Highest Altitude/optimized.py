class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        current = 0
        highest = 0
        for g in gain:
            current += g
            if current > highest:
                highest = current
        return highest
