# 901. Online Stock Span
- Difficulty: Medium
- Topic: Monotonic Stack

## 1. Problem in My Own Words
- We need to design a class `StockSpanner` that processes daily stock prices one by one. For each new price given to `next(price)`, we need to return its "span", which is the total number of consecutive days going backward (including today) where the stock price was less than or equal to today's price.

## 2. Key Idea / Pattern
Optimized: Monotonic Decreasing Stack

- If we store a stack of pairs `(price, span)`, we can keep the prices in strictly decreasing order. When a new price arrives, any previous days on top of the stack with a price less than or equal to the new price can be absorbed into today's span. We pop them off, add their spans to today's span, and push today's `(price, span)` onto the stack.

## 3. Step-by-Step Approach
1, In `__init__`, initialize an empty list `self.stack = []` to hold pairs of `(price, span)`.
2, In `next(price)`, start with `span = 1` (counting today itself).
3, While `self.stack` is not empty and the top pair's price `self.stack[-1][0] <= price`:
4, Pop the top pair and add its stored span to `span`.
5, Push the new `(price, span)` onto the stack.
6, Return `span`.

## 4. Walkthrough on an Example**
Example calls: `next(100)`, `next(80)`, `next(60)`, `next(70)`, `next(60)`, `next(75)`, `next(85)`

- next(100): stack empty -> push (100, 1), return 1.
- next(80): 80 <= 100? No -> push (80, 1), return 1.
- next(60): 60 <= 80? No -> push (60, 1), return 1.
- next(70): 70 <= 60? Yes -> pop (60, 1), span = 2. 70 <= 80? Yes -> pop (80, 1), span = 3. 70 <= 100? No -> push (70, 3), return 3.
- next(60): 60 <= 70? No -> push (60, 1), return 1.
- next(75): 75 <= 60? Yes -> pop (60, 1), span = 2. 75 <= 70? Yes -> pop (70, 3), span = 5. 75 <= 100? No -> push (75, 5), return 5.
- next(85): 85 <= 75? Yes -> pop (75, 5), span = 6. 85 <= 100? No -> push (85, 6), return 6.

## 5. Complexity
- Time: `O(1)` amortized per `next()` call. Although there is a `while` loop, each price pair is pushed once and popped at most once across all calls. Total time for n calls is O(n).
- Space: `O(n)` in the worst case (strictly decreasing prices) because the stack stores all n pairs.

## 6. Edge Cases
- Strictly decreasing prices: nothing is ever popped, each span is 1, stack grows to n.
- Strictly increasing prices: every previous pair is popped each time, stack size stays 1, spans are 1, 2, 3, ...
- Equal prices: the condition `<=` ensures equal prices are popped and combined into the span.
- First call: stack is empty, returns 1.

## 7. Attempts and Mistakes
- When I first looked at this problem, my brute-force instinct was to store all prices in a list and walk backward on every `next()` call until hitting a higher price, which takes O(n²) total time and causes a Time Limit Exceeded error. To optimize, I used a monotonic stack storing pairs of `(price, span)`. A common mistake is using `<` instead of `<=` in the while loop condition; since the span includes days where the price was less than or *equal*, equal prices must also be popped and merged.
