class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        freq = dict()

        for c in s:
            freq[c] = freq.get(c, 0) + 1
        
        for c in t:
            if c not in freq:
                return False
            
            freq[c] = freq.get(c) - 1

        
        return all(count == 0 for count in freq.values())



        