class Solution:
    def countBits(self, n: int) -> List[int]:
        res = []

        for num in range(0, n + 1):
            local_res = 0
            while num:
                local_res += num & 1
                num = num >> 1
            res.append(local_res)

        return res