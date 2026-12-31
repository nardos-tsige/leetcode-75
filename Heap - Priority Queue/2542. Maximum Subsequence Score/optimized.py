import heapq
class Solution:
    def maxScore(self, nums1: list[int], nums2: list[int], k: int) -> int:
        pairs = sorted(zip(nums2, nums1), reverse=True)
        heap = []
        total = 0
        answer = 0
        for nums2, nums1 in pairs:
            heapq.heappush(heap, nums1)
            total += nums1
            if len(heap) > k:
                total -= heapq.heappop(heap)
            if len(heap) == k:
                score = total * nums2
                answer = max(score, answer)
        return answer
