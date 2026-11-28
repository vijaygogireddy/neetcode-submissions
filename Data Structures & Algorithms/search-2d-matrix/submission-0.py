class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        rows, cols = len(matrix), len(matrix[0])

        toprow, botrow = 0, rows - 1

        while toprow <= botrow:
            
            row = toprow + (botrow-toprow) // 2

            if target > matrix[row][-1]:
                toprow = row + 1
            elif target < matrix[row][0]:
                botrow = row - 1
            else:
                break

        if toprow > botrow:
            return False
        
        l, r = 0, cols - 1

        while l <= r:
            mid = l + (r-l) // 2
            if target == matrix[row][mid]:
                return True
            elif target > matrix[row][mid]:
                l = mid + 1
            elif target < matrix[row][mid]:
                r = mid - 1

        return False
            
            


        

