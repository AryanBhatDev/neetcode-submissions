class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        n = len(nums)
        seen = dict()

        for i, x in enumerate(nums):

            complementary_num = target - x

            if complementary_num in seen:
                return [seen[complementary_num],i]

            seen[x] = i


        



            
        