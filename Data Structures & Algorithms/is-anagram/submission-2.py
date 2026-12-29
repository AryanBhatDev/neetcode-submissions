class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s)!= len(t): return False

        anagram_map_s = dict()
        anagram_map_t = dict()
        n = len(s)

        for i in range(n):
            anagram_map_s[s[i]]= anagram_map_s.get(s[i],0) + 1

            anagram_map_t[t[i]]= anagram_map_t.get(t[i],0) + 1
        
        
        for key,value in anagram_map_s.items():

            if value != anagram_map_t.get(key,0):
                return False
        
        return True




                