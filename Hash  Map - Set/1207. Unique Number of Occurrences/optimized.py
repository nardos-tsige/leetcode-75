class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        counts = {}
        for num in arr:
            if num in counts:
                counts[num] += 1
            else:
                counts[num] = 1
        frequencies = list(counts.values())
        return len(frequencies) == len(set(frequencies))
