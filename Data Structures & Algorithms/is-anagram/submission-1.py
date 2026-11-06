class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # the count of each character will be the same
        hashmap_1 = {}
        hashmap_2 = {}

        for c in s:
            hashmap_1[c] = hashmap_1.get(c, 0) + 1
        for c in t:
            hashmap_2[c] = hashmap_2.get(c, 0) + 1

        return hashmap_1 == hashmap_2