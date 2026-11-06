class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # hash table approach
        hashmap = {}

        for num in nums:
            if num in hashmap:
                return True
            else:
                hashmap[num] = hashmap.get(num, 0) + 1
        # hashmap.get(num, 0) returns 0 if the value does not exist in the hashmap
        # and returns the count if it exists
        return False