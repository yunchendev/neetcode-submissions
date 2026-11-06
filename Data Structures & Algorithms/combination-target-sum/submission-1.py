class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def backtrack(remaining, curr_combinations, start):
            if remaining == 0:
                res.append(list(curr_combinations))
                return

            if remaining < 0:
                return

            for i in range(start, len(nums)):
                curr_combinations.append(nums[i])

                backtrack(remaining - nums[i], curr_combinations, i)

                curr_combinations.pop()


        backtrack(target, [], 0)

        return res