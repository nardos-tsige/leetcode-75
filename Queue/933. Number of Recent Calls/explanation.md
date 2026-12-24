# 933. Number of Recent Calls
- Difficulty: Easy
- Topic: Queue
## 1. Problem in My Own Words
- We need to implement a RecentCounter class. Each time `ping(t)` is called with an increasing timestamp t, we record it and return how many requests occurred in the time range `[t - 3000, t]`.

## 2. Key Idea / Pattern
Optimized: Queue

- Because timestamps arrive in strictly increasing order, expired requests always expire from oldest to newest (FIFO). We can maintain a queue of active timestamps: append the new timestamp, pop all timestamps from the front that are less than t - 3000, and return the queue's length.

## 3. Step-by-Step Approach
1, In __init__, initialize an empty deque.
2, In ping(t), append t to the back of the deque.
3, While the front element of the deque is < t - 3000, pop it from the front.
4, Return the current length of the deque.

## 4. Walkthrough on an Example
- Calls: ping(1), ping(100), ping(3001), ping(3002)

- ping(1): queue=[1], return 1.
- ping(100): queue=[1, 100], return 2.
- ping(3001): t-3000=1, 1 is valid, queue=[1, 100, 3001], return 3.
- ping(3002): t-3000=2, pop 1, queue=[100, 3001, 3002], return 3.

## 5. Complexity
- Time: `O(1)` amortized per ping. Each timestamp is appended once and popped at most once.
- Space: `O(w)`, where w is the maximum number of timestamps within a 3000ms window(bounded by number of pings).

## 6. Edge Cases
- First ping: queue has 1 element, returns 1.
- Large time gaps: old timestamps all popped, queue shrinks to 1, returns 1.
- Many rapid pings within 3000ms: none popped, queue grows and returns total count.
- Exact boundary t - 3000: problem says inclusive `[t - 3000, t]`, so we only pop when < t - 3000, not <=.

## 7. Attempts and Mistakes
- When I first looked at this problem, my instinct was to store all timestamps in a list and count valid ones with a loop on every ping, which is `O(n²)` total. To fix this, I used a deque to slide the window in `O(1)` amortized time. I attached the code, though.
