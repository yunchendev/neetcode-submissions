class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # use list comprehension to flatten the matrix
        flat_matrix = [item for sublist in matrix for item in sublist]
        l, r = 0, len(flat_matrix) - 1

        while l <= r:
            mid = l + ((r - l) // 2)

            if flat_matrix[mid] > target:
                r = mid - 1
            elif flat_matrix[mid] < target:
                l = mid + 1
            else:
                return True
        return False