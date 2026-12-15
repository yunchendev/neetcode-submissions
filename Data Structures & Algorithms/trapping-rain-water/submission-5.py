class Solution:
    def trap(self, height: List[int]) -> int:
        left_max = [0] * len(height) 
        right_max = [0] * len(height) 
        curr = 0
        for i in range(len(height)): 
            curr = max(curr, height[i])
            left_max[i] = curr

        curr = 0

        for i in range(len(height) - 1, -1, -1):
            curr = max(curr, height[i])
            right_max[i] = curr

        res = 0
        for i in range(len(height)):
            res += min(left_max[i], right_max[i]) - height[i]

        return res
