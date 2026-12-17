# 735. Asteroid Collision
- Difficulty: Medium
- Topic: Stack

## 1. Problem in My Own Words
- We are given an array of integers representing asteroids, `asteroids`. Positive numbers move right, negative numbers move left. The absolute value is the size. When a right-moving asteroid meets a left-moving asteroid, the smaller one explodes. If they are the same size, both explode. Asteroids moving in the same direction never collide. We need to return the final state of the asteroids.

## 2. Key Idea / Pattern
Optimized: Stack

- We can use a Stack to simulate the collisions. We iterate through the asteroids. If an asteroid is moving right, it's safe for now, so we push it onto the stack. If an asteroid is moving left, it might collide with the top of the stack. We use a while loop to resolve collisions until the moving-left asteroid is destroyed or the stack is empty.

## 3. Step-by-Step Approach
1, Initialize an empty stack.
2, Loop through each asteroid in the input array.
3, Check for a collision: current asteroid is moving left(ast < 0), stack is not empty, and top of stack is moving right (stack[-1] > 0).
4, While colliding, compare sizes. If top is smaller, pop it. If top is larger, current dies (alive = False). If equal, pop top and current dies.
5, If the asteroid is still alive after the while loop, push it onto the stack.

## 4. Walkthrough on an Example
- Input: asteroids = `[5, 10, -5]`
- 5: Stack is empty. Push 5. Stack = [5].
- 10: Top is 5 (moving right). 10 also moves right. Push 10. Stack = [5, 10].
- -5: Top is 10 (moving right), current is -5 (moving left). Collision! 10 > 5, so -5 dies.
- Return [5, 10].

## 5. Complexity
- Time: `O(n)`. We iterate through the array once. Each asteroid is pushed and popped at most once.
- Space: `O(n)`. In the worst case(all right-moving), the stack holds all n asteroids.

## 6. Edge Cases
- All moving right: `[1, 2, 3]`, returns `[1, 2, 3]`.
- All moving left: `[-1, -2, -3]`, returns `[-1, -2, -3]`.
- Equal sizes: `[5, -5]`, both explode, returns `[]`.
- One big destroys many: `[10, 2, 3, -15]`, -15 destroys 3, 2, and 10, returns `[-15]`.

## 7. Attempts and Mistakes
- When I first looked at this problem, my instinct was to iterate and compare adjacent elements linearly, removing exploded asteroids and restarting the scan. This gave `O(n²)` time and caused a Time Limit Exceeded error. 
- I also forgot to check that the current asteroid is moving left(ast < 0) before checking the stack, otherwise, a right-moving asteroid will incorrectly collide with something behind it.
