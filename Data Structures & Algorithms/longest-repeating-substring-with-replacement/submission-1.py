class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {} 
        res = 0
        
        l = 0
        maxf = 0
        for r in range(len(s)):
            # increment the count for each character
            count[s[r]] = 1 + count.get(s[r], 0)
            # keep track of what character is the most frequent
            maxf = max(maxf, count[s[r]])

            # check the size of substring
            # make sure that the amount of char. replacements is less than k
            # if not then move the pointer over for l until it is
            # and decrement the count at s[l]
            while (r - l + 1) - maxf > k:
                # 
                count[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
        return res