class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        res = []

        def backtrack(i, subset):
            # base case

            if i == len(nums):
                res.append(subset[:])
                return
            # decision 1: include

            subset.append(nums[i])
            backtrack(i + 1, subset)

            # decision 2: exclude

            subset.pop()
            backtrack(i + 1, subset)

            return
        
        backtrack(0, [])

        return res