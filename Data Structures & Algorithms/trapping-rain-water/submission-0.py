class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0
        l, r = 0, len(height) - 1
        left_max, right_max = height[l], height[r]

        res = 0

        while l < r:
            print(f"l: {l}, r: {r}")

            print(f"left_max: {left_max}, right_max: {right_max}")
            
            if left_max < right_max:
                l += 1
                left_max = max(left_max, height[l])
                res += left_max - height[l]
            else:
                r -= 1
                right_max = max(right_max, height[r])

                res += right_max - height[r]
            print(f"result: {res} \n")
        return res