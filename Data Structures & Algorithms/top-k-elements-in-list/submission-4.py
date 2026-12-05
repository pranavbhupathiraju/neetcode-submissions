import heapq
from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        counts = Counter(nums)
        heap = []

        for num, count in counts.items():
            heapq.heappush_max(heap, (count, num))

        ans = []
        for _ in range(k):
            curr = heapq.heappop_max(heap)
            ans.append(curr[1])

        return ans




        