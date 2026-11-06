class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        int_dict = {}

        for i, num in enumerate(nums):
            diff = target - num
            if diff in int_dict:
                return [int_dict[diff], i]
            else:
                int_dict[num] = i