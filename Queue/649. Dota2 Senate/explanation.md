# 649. Dota2 Senate
- Difficulty: Medium
- Topic: Queue

## 1. Problem in My Own Words
- There are `Radiant ('R')` and `Dire ('D')` senators in a circular line. Each round, active senators can ban one opponent's voting right for all future rounds. The optimal move is to ban the next opponent in line. We need to find which party wins.

## 2. Key Idea / Pattern
**Optimized: Two Queues(Greedy Simulation)**

- Using two queues to store the indices of 'R' and 'D' senators, we compare the indices at the front. The smaller index acts first, bans the opponent, and re-enters the queue at the back with `index + n` for the next round. Repeat until one party's queue is empty.

## 3. Step-by-Step Approach
1, Create two deques, r_queue and d_queue, to store indices of 'R' and 'D' senators.
2, Populate the queues by iterating through senate with index i.
3, While both queues are non-empty:
4, Pop the front index from each: r_idx and d_idx.
5, Whoever has the smaller index wins the ban and appends their index + len(senate) to the back of their queue.
6, When the loop ends, whichever queue is non-empty wins.

## 4. Walkthrough on an Example
- Input: senate = "RDD"

- r_queue = [0], d_queue = [1, 2], n = 3.
- Round 1: r_idx = 0, d_idx = 1. 0 < 1, R wins, r_queue = [3], d_queue = [2].
- Round 2: r_idx = 3, d_idx = 2. 2 < 3, D wins, d_queue = [5], r_queue = [].
- r_queue is empty -> Return "Dire".

## 5. Complexity
- Time: `O(n)`. Each senator is popped and pushed at most once per elimination cycle until one party is wiped out.
- Space: `O(n)`. The two queues store up to n indices in total.

## 6. Edge Cases
- All same party: one queue is empty from the start, returns that party immediately.
- Single senator: returns that senator's party.
- Alternating R and D: queues stay balanced until one side gets ahead by index order.
- Large senate: `O(n)` ensures it passes easily.

## 7. Attempts and Mistakes
- I made a common mistake that's forgetting to add `+ n` when pushing the winner back into the queue; without `+ n`, their index will always be smaller than opponents in the next round and they'd unfairly keep acting first forever.
