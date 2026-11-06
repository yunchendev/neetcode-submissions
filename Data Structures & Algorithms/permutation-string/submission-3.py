class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_length = len(s1)
        s2_length = len(s2)

        if s1_length > s2_length:
            return False

        s1_count = Counter(s1)
        # the first window
        window_count = Counter(s2[:s1_length])

        if s1_count == window_count:
            return True

        for i in range(s1_length, s2_length):
            # begin sliding window
            char_in = s2[i]
            window_count[char_in] += 1
            # remove the value that is no longer in the window
            char_out = s2[i - s1_length]
            window_count[char_out] -= 1
            # clean up the window count to maintain Counter equality
            if window_count[char_out] == 0:
                del window_count[char_out]
            if window_count == s1_count:
                return True
        return False

