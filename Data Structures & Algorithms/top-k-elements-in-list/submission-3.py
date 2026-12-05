import heapq
from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        counts = Counter(nums)
        heap = []
        ans = []

        for num, freq in counts.items():
            heap.append((freq, num))

        heapq.heapify_max(heap)

        for _ in range(k):
            freq, num = heapq.heappop_max(heap)
            ans.append(num)

        return ans
            


        