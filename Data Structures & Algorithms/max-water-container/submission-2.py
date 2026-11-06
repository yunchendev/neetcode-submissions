class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area = 0

        left, right = 0, len(heights) - 1

        while left < right:
            curr_max = (right - left) * (min(heights[left], heights[right]))
            max_area = max(max_area, curr_max)

            if heights[left] >= heights[right]:
                
                right -= 1
            else:
                left += 1
            
        return max_area