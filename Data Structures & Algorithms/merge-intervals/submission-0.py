class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals or len(intervals) == 1:
            return intervals

        intervals.sort(key=lambda x: x[0])

        merged = []
        for start, end in intervals:
            

            if not merged:
                merged.append([start, end])
            else:
                prev_start, prev_end = merged[-1]

                if start > prev_end:
                    merged.append([start, end])
                else:
                    merged[-1][-1] = max(end, prev_end)


    
        return merged