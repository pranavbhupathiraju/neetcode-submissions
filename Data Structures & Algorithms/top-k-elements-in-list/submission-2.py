from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        counts = Counter(nums)
        mostCommon = counts.most_common()

        result = []

        for i in range(0, k):
            result.append(mostCommon[i][0])
            

        return result
        