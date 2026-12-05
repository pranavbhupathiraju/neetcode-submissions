class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        prev = dict()

        for ind, num in enumerate(nums):
            k = target - num
            if k in prev:
                return [prev[k], ind]
            
            prev[num] = ind

        return []

        