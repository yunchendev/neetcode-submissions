class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        for i in range(len(numbers)):
            val = target - numbers[i]
            # val is the number we need to find in the array
            left, right = i + 1, len(numbers) - 1

            while left <= right: 
                mid = (left + right) // 2

                if val < numbers[mid]:
                    right = mid - 1
                elif val > numbers[mid]:
                    left = mid + 1
                else: 
                    return [i + 1, mid + 1] 
        
        return [0]

