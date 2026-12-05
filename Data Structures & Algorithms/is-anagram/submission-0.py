from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        countsS = Counter(s)
        countsT = Counter(t)

        if countsS == countsT:
            return True

        return False
        