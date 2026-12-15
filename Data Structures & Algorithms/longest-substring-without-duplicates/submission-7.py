class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # two pointer solution where if

        seen = set()
        max_len = 0
        left = 0

        for right in range(len(s)):
            c = s[right]

            while c in seen: 
                seen.remove(s[left])
                left += 1

            seen.add(c)

            max_len = max(max_len, right - left + 1)

        return max_len
