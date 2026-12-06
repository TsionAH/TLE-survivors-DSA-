class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        row = len(matrix)
        col = len(matrix[0]) - 1
        left = 0
        right = row -1 
        while left <= right:
            mid = left + (right - left)//2
            if matrix[mid][col] == target:
                return True
            if matrix[mid][0] <= target < matrix[mid][col]:
                l = 0
                r = col
                while l <= r:
                    m = l + (r-l)//2
                    if matrix[mid][m] == target:
                        return True
                    elif matrix[mid][m] < target:
                        l = m + 1
                    else:
                        r = m -1
                else:
                    return False
            elif matrix[mid][col] < target:
                left = mid + 1
            else:
                right = mid - 1
        return False
