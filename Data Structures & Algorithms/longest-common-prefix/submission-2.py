class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        res = ""

        #compare with the first word, that isnt wrong

        comparison_word = strs[0]

        for i in range(len(comparison_word)):
            
            for word in strs:
                if i == len(word) or word [i] != comparison_word[i]:
                    return res

            res += comparison_word[i]
        
        return res
        

        




        
        