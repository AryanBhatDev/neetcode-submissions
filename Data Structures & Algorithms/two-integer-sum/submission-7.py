class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        value_index_map = dict()


        for i, x in enumerate(nums):

            complementary_num = target - x

            if complementary_num in value_index_map:
                return [value_index_map[complementary_num],i]

            value_index_map[x] = i
        
                