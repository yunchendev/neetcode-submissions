class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        res = []
        
        for i in range(len(nums)-2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            curr = nums[i]

            l, r = i + 1, len(nums) - 1

            while l < r: 
                total = nums[l] + nums[r]

                if total < -curr:
                    l += 1
                elif total > -curr:
                    r -= 1
                else: 
                    res.append([curr, nums[l], nums[r]])
                    l += 1
                    r -= 1

                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                    while l < r and nums[r] == nums[r + 1]:
                        r -= 1

        return res
