# 11. Container With Most Water
- Difficulty: Medium
- Topic: Array, Two Pointers
# 1. Problem in My Own Words
- We are given an array of integers where each number represents the height of a vertical line drawn on a graph. The distance between any two lines is the index
difference, and the height of the water they can hold is limited by the shorter line. We need to find the two lines that, together with the x-axis, form a container
that holds the maximum amount of water.
# 2. Key Idea / Pattern
** Optimized: Two pointers**
- We initialize two pointers, left at the start of the array and right at the end. This gives us the maximum possible width. We calculate the area, and then move the pointer that points to the shorter line inward, 
hoping to find a taller line to compensate for the lost width.
# 3. Step-by-Step Approach
1, Initialize two pointers, `left = 0` and `right = len(height) - 1`, to start with the widest possible container. 
2, Initialize `max_water = 0` to keep track of the highest area found. 
3, While `left < right`, calculate the area using the current pointers and update `max_water`. 
4, To try and find a taller line, compare the heights at `left` and `right`. 
5, If `height[left]` is smaller, increment `left`. Otherwise, decrement right. Repeat until the pointers meet.
# 4. Walkthrough on an Example
- **Input:** `height = [1, 8, 6, 2, 5, 4, 8, 3, 7]`
- Initialize `left = 0`, `right = 8`. `max_water = 0`.
- Loop 1: `left = 0` (height 1), `right = 8` (height 7). `Width = 8`, `Height = min(1, 7) = 1`. `Area = 8`. `max_water = 8`. Since `left` height is smaller, move `left` to 1.
- Loop 2: `left = 1` (height 8), `right = 8` (height 7). Width = 7, Height = min(8, 7) = 7. Area = 49. max_water = 49. Since right height is smaller, move right to 7.
- Loop 3: `left = 1` (height 8), `right = 7` (height 3). Width = 6, Height = min(8, 3) = 3. Area = 18. max_water remains 49. Move right to 6.
- Loop 4: `left = 1` (height 8), `right = 6`(height 8). Width = 5, Height = min(8, 8) = 8. Area = 40. max_water remains 49. Heights are equal, move right to 5.
- Loop 5: `left = 1` (height 8), `right = 5`(height 4). Width = 4, Height = min(8, 4) = 4. Area = 16. max_water remains 49. Move right to 4.
- Loop 6: `left = 1` (height 8), `right = 4`(height 5). Width = 3, Height = min(8, 5) = 5. Area = 15. max_water remains 49. Move right to 3.
- Loop 7: `left = 1` (height 8), `right = 3`(height 2). Width = 2, Height = min(8, 2) = 2. Area = 4. max_water remains 49. Move right to 2.
- Loop 8: `left = 1` (height 8), `right = 2`(height 6). Width = 1, Height = min(8, 6) = 6. Area = 6. max_water remains 49. Move right to 1.

Pointers meet (`left == right`). Loop ends. Return max_water which is 49.

# 5. Complexity
Time: O(n). We iterate through the array exactly once.
Space: O(1). We only use a few integer variables (max_water, left, right, current_area) to track our positions, regardless of the input size.

# 6. Edge Cases
- Only two lines: `[1, 1]`, The loop runs once and returns the area immediately.
- All lines are the same height: `[5, 5, 5, 5]`, The area will just be the maximum width multiplied by 5.
- Strictly increasing or decreasing heights: `[1, 2, 3, 4]`, The pointers will always move in one direction, correctly finding the max area.
- One line is extremely tall, the rest are short: The algorithm will correctly move the short pointers inward until it finds another tall line.
# 7. Attempts and Mistakes
- Mistakes: When I first looked at this problem, my instinct was to use a brute-force approach. I planned to use two nested loops to check every single possible pair of lines
to calculate the area, keeping track of the maximum. While this logic is perfectly correct and easy to write, it resulted in an `O(n²)` time complexity. On a large dataset, this approach
 is way too slow and will cause a Time Limit Exceeded (TLE) error. To fix this, I had to realize that we don't need to check every pair. By using the two-pointer approach and always
moving the shorter line, we can eliminate useless pairs and find the answer in just O(n) time.
