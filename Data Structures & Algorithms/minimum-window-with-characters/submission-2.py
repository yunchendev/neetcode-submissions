class Solution:
    def minWindow(self, s: str, t: str) -> str:
        left, right = 0, 0
        need = Counter(t)
        window = defaultdict(int)
        start = 0
        size = 0
        min_len = float('inf')
        if len(t) > len(s):
            return ""

        while right < len(s):
            # only add values to the window if they're in need
            val = s[right] 
            right += 1
            if val in need:
                window[val] += 1
                if window[val] == need[val]:
                    size += 1
            while size == len(need):
                if right - left < min_len:
                    start = left
                    min_len = min(min_len, right - left)
                
                val = s[left]
                left += 1
                if val in need:
                    if window[val] == need[val]:
                        size -= 1
                    window[val] -= 1
    

        return s[start:start + min_len] if min_len != float('inf') else ""