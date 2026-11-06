class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        # math approach
        n = len(nums)

        total = n * (n + 1) // 2
        
        return total - sum(nums)