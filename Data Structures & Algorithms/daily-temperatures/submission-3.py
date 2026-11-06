class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = [] # pair [temp,day_index]

        for curr_day, temp in enumerate(temperatures):
            while stack and temp > stack[-1][0]:
                past_temp, past_day = stack.pop()
                res[past_day] = curr_day - past_day
            stack.append((temp, curr_day))

        return res