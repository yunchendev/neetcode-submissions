class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # the count of each character will be the same
        hashmap_1 = {}
        hashmap_2 = {}

        if len(s) != len(t):
            return False
            
        for i in range(len(s)):
            hashmap_1[s[i]] = hashmap_1.get(s[i], 0) + 1
            hashmap_2[t[i]] = hashmap_2.get(t[i], 0) + 1


        return hashmap_1 == hashmap_2