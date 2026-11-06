class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # initialize a dict for coutn
        count = {}

        # create a List of empty arrays for the all possible elements
        freq = [[] for i in range(len(nums) + 1)]

        # for each number in nums increment the count for that element
        for num in nums:
            count[num] = 1 + count.get(num, 0)

        # at this point you will have an hashmap where the key is the element
        # and the value will be the occurence

        # for every key value pair in dict 
        for key, val  in count.items():
            freq[val].append(key)
        print(freq)
        res = [] 

        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res
                

        return None
        
        
