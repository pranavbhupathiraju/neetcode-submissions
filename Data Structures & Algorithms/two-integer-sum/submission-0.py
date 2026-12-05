
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        seen = dict()

        for ind, num in enumerate(nums):
            if target - num in seen.values():
                for prevInd in seen:
                    if seen[prevInd] == target - num:
                        return [prevInd, ind]
            else:
                seen[ind] = num


        