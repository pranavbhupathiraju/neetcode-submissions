class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        alnumS = "".join(char for char in s if char.isalnum())
        alnumS = alnumS.lower().strip()
        print(alnumS)
        left = 0
        right = len(alnumS) - 1

        while left < right:
            if alnumS[left] != alnumS[right]:
                return False
            left += 1
            right -= 1

        return True
            