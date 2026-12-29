class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq = dict()
        result = []

        for num in nums:
            freq[num] = freq.get(num,0) + 1

        
        sorted_freq = dict(sorted(freq.items(),key=lambda item:item[1], reverse=True))

        top_k_elems = (list(sorted_freq.items()))[:k]

        for i,j in top_k_elems:
            result.append(i)
        
        return result

        