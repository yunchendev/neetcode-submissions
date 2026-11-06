class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        print(res)
        return res

    def decode(self, s: str) -> List[str]:
        i = 0
        res = []
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            # once you have found the index for # i -> j is the integer

            length = int(s[i:j])
            i = j + 1
            j = i + length

            res.append(s[i:j])
            i = j

        return res
