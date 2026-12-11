class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        counts = []
        unique_nums = set(arr)
        for num in unique_nums:
            count = 0
            for item in arr:
                if item == num:
                    count += 1
            counts.append(count)
        return len(counts) == len(set(counts))
