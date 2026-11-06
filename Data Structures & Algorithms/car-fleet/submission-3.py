class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)
        stack = []
        # example provided
        # [1, 4] and [3, 2]
        # becomes [4,2] and [1,3]
        # calc. the amount of time
        # the stack should be monotonic increasing
        for pos, spd in cars:
            time = (target - pos) / spd
            if not stack or stack[-1] < time:
                stack.append(time)

            
        return len(stack)