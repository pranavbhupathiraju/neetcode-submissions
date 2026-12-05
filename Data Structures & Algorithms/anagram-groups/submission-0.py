from collections import Counter
from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        result = []
        added = 0

        for string in strs:
            added = 0
            
            for anagrams in result:
                if Counter(string) == Counter(anagrams[0]):
                    anagrams.append(string)
                    added = 1
                    break
            if added == 0:
                result.append([string])
        
        return result