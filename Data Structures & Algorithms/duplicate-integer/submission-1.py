class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        mySet = set()
        for x in nums:
            mySet.add(x)

        if(len(nums) == len(mySet)):
            return False
        else:
            return True
         