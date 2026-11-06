class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = [] # pair of (index, temp)

        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][1]:
                # print(f"stack: {stack}")
                index, temp = stack.pop()

                # print(f"index: {index}, temp: {temp}")
                res[index] = i - index
            
            stack.append([i, t])

        return res