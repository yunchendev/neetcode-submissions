class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        
        def dfs(i, curr, total):
            # base case
            if total == target: 
                # found valid sum
                res.append(curr.copy())
                return
            if total > target or i >= len(nums):
                return 

            # option 1: include candidate
            curr.append(nums[i])
            # continue to use the same num
            dfs(i, curr, total + nums[i])

            # backtrack
            curr.pop()
            # option 2: move onto next candidate
            dfs(i + 1, curr, total)
        
        dfs(0, [], 0)

        return res