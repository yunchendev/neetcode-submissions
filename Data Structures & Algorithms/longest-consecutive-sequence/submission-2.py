class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        longest = 0 

        for num in numSet:
            # check if num - 1 is in the set
            # if not then begin checking the length of the sequence
            if (num - 1) not in numSet:
                length = 1
                while (num + length) in numSet:
                    length += 1
                # when the sequence has ended, save the length
                longest = max(length, longest)

        return longest
                

