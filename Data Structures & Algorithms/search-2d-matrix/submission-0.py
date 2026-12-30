class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        row = len(matrix)
        col = len(matrix[0])

        left = 0
        right = row * col - 1

        while left <= right:

            mid = (right + left) // 2

            midRow = mid // col

            midCol = mid % col

            if matrix[midRow][midCol] == target:
                return True

            if matrix[midRow][midCol] < target:
                left = mid + 1
            else:
                right = mid - 1

        return False