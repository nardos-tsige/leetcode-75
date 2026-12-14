class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        n = len(grid)
        count = 0
        for r in range(n):
            for c in range(n):
                match = True
                for i in range(n):
                    if grid[r][i] != grid[i][c]:
                        match = False
                        break
                if match:
                    count += 1
        return count
