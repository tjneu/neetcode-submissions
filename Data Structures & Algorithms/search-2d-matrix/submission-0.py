class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        m, n = len(matrix), len(matrix[0])
        lo, hi = 0, (m*n) - 1

        while lo <= hi:
            mid = (lo + hi) // 2
            print(lo, mid, hi)

            r, c = (mid // n), (mid % n)
            if target == matrix[r][c]:
                return True
            elif target < matrix[r][c]:
                hi = mid - 1
            else:
                lo = mid + 1
        
        return False
