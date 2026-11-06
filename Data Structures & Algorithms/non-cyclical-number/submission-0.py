class Solution:
    def isHappy(self, n: int) -> bool:
        hash_set = set()

        while n not in hash_set:
            hash_set.add(n)
            n = self.helper(n)
            if n == 1:
                return True



        return False

    def helper(self, n):
        res = 0

        while n:
            digit = n % 10
            digit = digit ** 2
            res += digit

            n = n // 10
        return res