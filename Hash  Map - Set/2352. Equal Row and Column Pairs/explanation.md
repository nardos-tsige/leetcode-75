# 2352. Equal Row and Column Pairs
- Difficulty: Medium
- Topic: Hash Table

**1. Problem in My Own Words**
- We are given an `n x n` matrix. We need to count how many pairs of(row i, column j) are identical arrays when read in order. Row `i` is read left-to-right, and column `j` is read top-to-bottom.

**2. Key Idea / Pattern**
**Optimized: **Hash Map Counting

- Comparing every row to every column directly takes `O(n³)` time. Instead, we can store all the rows in a Hash Map (Dictionary) by converting each row into a tuple, counting how many times each unique row appears. Then, for each column, we convert it to a tuple and check if it exists in the Hash Map. If it does, we add its stored frequency to our answer.

**3. Step-by-Step Approach**
1, Initialize a dictionary `row_counts` to store the frequencies of rows.
2, Loop through every row in `grid`, convert it to a tuple, and increment its count in `row_counts`.
3, Initialize a `count` variable to 0.
4, Loop through each column index `c` from 0 to n-1.
5, Build the column tuple by taking `grid[r][c]` for each row `r`. If this tuple is in `row_counts`, add `row_counts[col_tuple]` to `count`. Return `count`.

**4. Walkthrough on an Example**
- **Input: **`grid = [[3,2,1],[1,7,6],[2,7,7]]`

Row counts: `{(3,2,1): 1, (1,7,6): 1, (2,7,7): 1}`.

Column 0: `(3,1,2)` -> not found.
Column 1: `(2,7,7)` -> found! count += 1.
Column 2: `(1,6,7)` -> not found.

Return 1.

**5. Complexity**
- **Time: **`O(n²)`. Creating the row tuples takes O(n²) total (n rows of length n). Checking all columns also takes O(n²) total. Looking up tuples in a dictionary takes O(1) average time.
- **Space: **`O(n²)`. The dictionary stores up to n tuples, each of length n, which takes O(n²) space.

**6. Edge Cases**
- All identical rows and columns: [[1,1],[1,1]], row count of (1,1) is 2. Both columns match, so it adds 2 twice = 4 pairs.
- Matrix of size 1x1: [[5]], row (5) matches col (5), returns 1.
- No matches at all: [[1,2],[3,4]], returns 0.

**7. Attempts and Mistakes**
- When I first looked at this problem, my instinct was to use three nested loops to compare every row with every column element by element. While this gives the correct answer, it results in `O(n³)` time complexity and causes a Time Limit Exceeded error.
