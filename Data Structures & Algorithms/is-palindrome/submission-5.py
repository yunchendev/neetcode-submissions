class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        convertedString = ''

        for c in s:
            if c.isalnum():
                convertedString += (c.lower())

        return convertedString == convertedString[::-1]