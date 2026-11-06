class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res = 0

        l, r = 0, len(heights) - 1

        while l < r:
            cur_rres = (r - l) * (min(heights[l], heights[r]))
            res = max(res, cur_rres)

            if heights[l] > heights[r]:
                r -= 1
            else:
                l += 1
        return res