class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        if len(nums) < 3:
            res.append([])
            return res

        
        for i in range(len(nums)):
            for j in range(1, len(nums), 1):
                for k in range(2, len(nums), 1):
                    if nums[i] + nums[j] + nums[k] == 0 and i != j and j != k and i != k:
                        sub_res = [nums[i], nums[j], nums[k]]
                        sub_res.sort()
                        if sub_res not in res:
                            res.append(sub_res)

        return res
        