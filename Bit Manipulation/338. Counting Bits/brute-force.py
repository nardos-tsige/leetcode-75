class Solution:
    def countBits(self, n: int) -> list[int]:
        ans = []
        for i in range(n + 1):
            x = i
            count = 0
            while x > 0:
                if x & 1 == 1:
                    count += 1
                x >>= 1
            ans.append(count)
        return ans
