class Solution:
    def trap(self, height: List[int]) -> int:
        # get left max and right max

        left_max, right_max = [0] * len(height), [0] * len(height)

        curr_max = 0

        water = [0] * len(height)
        for i in range(len(height)):
            curr_max = max(height[i], curr_max)

            left_max[i] = curr_max

        curr_max = 0

        for i in range(len(height) - 1, -1, -1):
            curr_max = max(height[i], curr_max)

            right_max[i] = curr_max

        # print(left_max)
        # print(right_max)

        for i in range(len(height)):
            water[i] = min(left_max[i], right_max[i]) - height[i]

        return sum(water)