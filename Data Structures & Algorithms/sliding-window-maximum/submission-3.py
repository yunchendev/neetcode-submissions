class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []

        q = deque()

        for i in range(len(nums)):
            # check if the element is in the range of window

            if q and q[0] < i - k + 1:
                q.popleft()
            
            while q and nums[q[-1]] < nums[i]:
                q.pop()
            q.append(i)

            # append to result
            if i >= k - 1:
                res.append(nums[q[0]])
        
        return res