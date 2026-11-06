class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()  # O(n log n)
        results = set()

        for i in range(len(nums)):  # O(n)
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left, right = i + 1, len(nums) - 1

            while left < right:  # O(n) per i in worst case
                total = nums[i] + nums[left] + nums[right]

                if total == 0:
                    results.add((nums[i], nums[left], nums[right]))
                    left += 1
                    right -= 1
                elif total < 0:
                    left += 1
                else:
                    right -= 1

        return [list(t) for t in results]  # O(k), where k = number of triplets