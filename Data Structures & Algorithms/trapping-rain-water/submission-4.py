class Solution:
    def trap(self, height: List[int]) -> int:
        # get left max and right max

        left_max, right_max = [0] * len(height), [0] * len(height)

        curr_max = 0

        water = [0] * len(height)
        for i in range(len(height)):
            curr_max = max(height[i], curr_max)
            left_max[i] = curr_max
        right_max = 0
        water = 0

        for i in range(len(height) - 1, -1, -1):
            right_max = max(height[i], right_max)
            water += min(left_max[i], right_max) - height[i]

        return water