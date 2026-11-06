class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        left = 0

        count = [0] * (len(nums) - k + 1)
        cur_max = 0
        while left < len(nums) - k + 1:
            print(nums[left:left + k])
            cur_max = max(nums[left:left + k])
            count[left] = cur_max
            left += 1
        return count