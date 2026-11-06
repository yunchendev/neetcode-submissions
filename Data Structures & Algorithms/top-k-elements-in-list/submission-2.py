class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        resulting_arr = []
        result = counter.most_common(k)

        print(result)
        for key, value in result:
            resulting_arr.append(key)
        
        return resulting_arr
        # you can use a counter but then the values are going to out 
        # of order
