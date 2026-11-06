class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        def backtrack(path): 
            if len(path) == len(nums):
                res.append(path.copy())
                return
            
            for num in nums:
                if num in path: # skip used numbers
                    continue
                path.append(num)
                backtrack(path)
                path.pop() # backtrack - undo choice
        
        backtrack([])

        return res
            
