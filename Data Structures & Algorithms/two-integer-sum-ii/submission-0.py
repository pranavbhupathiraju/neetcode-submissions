class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        right = 1

        for i in range(len(numbers)):
            right = i + 1
            while right < len(numbers):
                if numbers[i] + numbers[right] == target:
                    return [i + 1, right + 1]

                right += 1