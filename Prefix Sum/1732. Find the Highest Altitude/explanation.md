# 1732. Find the Highest Altitude
- Difficulty: Easy
- Topic: Prefix Sum

## 1. Problem in My Own Words
- A biker starts at altitude 0. We are given an array of altitude gains between stops, `gain`. We need to track the running sum of these gains and return the highest altitude reached during the trip, including the starting altitude of 0.

## 2. Key Idea / Pattern
**Optimized: **Prefix Sum

- Each altitude is just the cumulative sum(prefix sum) of the gains up to that point. We don't need to store all the altitudes; we can just maintain a running sum(`current`) and keep track of the maximum value seen so far(`highest`).

**3. Step-by-Step Approach**
1, Initialize `current = 0` to track the running altitude, and `highest = 0` to track the maximum altitude (starting at 0).
2, Loop through each gain in the `gain` array.
3, Add the current gain to `current`.
4, If `current` is greater than `highest`, update `highest = current`.
5, After the loop, return `highest`.

**4. Walkthrough on an Example**
- **Input: **`gain = [-5, 1, 5, 0, -7]`

current = 0, highest = 0.
Gain -5: current = -5. highest stays 0.
Gain 1: current = -4. highest stays 0.
Gain 5: current = 1. highest becomes 1.
Gain 0: current = 1. highest stays 1.
Gain -7: current = -6. highest stays 1.

Return 1.

**5. Complexity**
- **Time: **`O(n)`. We iterate through the gain array exactly once.
- **Space: **`O(1)`. We only use two integer variables (`current` and `highest`).

**6. Edge Cases**
- All negative gains: `[-1, -2, -3]`, current goes down, highest stays 0, returns 0.
- All positive gains: `[1, 2, 3]`, highest updates every time, returns 6.
- Single element: `[5]`, returns 5. `[-5]`, returns 0.

**7. Attempts and Mistakes**
- When I first looked at this problem, my instinct was to build a new list of all the altitudes, starting with 0, and then call max() on it. While this works perfectly and runs in `O(n)` time, it uses `O(n)` extra space unnecessarily. To optimize it, I realized I only need to track the current altitude and the highest seen so far in variables, reducing the space complexity to `O(1)`. 
