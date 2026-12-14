class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        n = len(grid)
        row_counts = {}
        for row in grid:
            row_tuple = tuple(row)
            if row_tuple in row_counts:
                row_counts[row_tuple] += 1
            else:
                row_counts[row_tuple] = 1
        count = 0
        for c in range(n):
            col_tuple = tuple(grid[r][c] for r in range(n))
            if col_tuple in row_counts:
                count += row_counts[col_tuple]
        return count
