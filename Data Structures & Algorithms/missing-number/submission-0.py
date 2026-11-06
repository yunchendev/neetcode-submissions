class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        # bit manipulation approach
        n = len(nums)
        res = 0
        for i in range(n + 1):
            res ^= i
        for num in nums:
            res ^= num
        return res