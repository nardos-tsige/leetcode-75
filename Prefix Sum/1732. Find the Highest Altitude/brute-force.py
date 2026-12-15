class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        altitudes = [0]
        current = 0
        for g in gain:
            current += g
            altitudes.append(current)
        return max(altitudes)
