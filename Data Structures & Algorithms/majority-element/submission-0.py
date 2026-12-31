class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        mapped = {}

        for num in nums:
            mapped[num] = mapped.get(num,0) + 1
            if mapped[num] > len(nums)//2:
                return num

        
        