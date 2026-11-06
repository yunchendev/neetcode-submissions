class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        # get the number of rows and cols in the matrix
        rows, cols = len(matrix), len(matrix[0])

        # set the top and bottom

        top, bot = 0, rows - 1

        while top <= bot:
            mid_row = (top + bot) // 2

            if target > matrix[mid_row][-1]:
                top = mid_row + 1
            elif target < matrix[mid_row][0]:
                bot = mid_row - 1
            else:
                # the row potentially containing the target is found
                break

        if not (top <= bot):
            return False

        row = (top + bot) // 2
        left, right = 0, cols - 1

        while left <= right:
            mid = (left + right) // 2
            if target > matrix[row][mid]:
                left = mid + 1
            elif target < matrix[row][mid]: 
                right = mid - 1
            else:
                return True
        return False

        
