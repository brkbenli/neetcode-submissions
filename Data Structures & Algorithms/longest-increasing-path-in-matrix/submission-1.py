class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        
        memo = {}
        def recurseDFS(i, j, prev):
            
            if i >= len(matrix) or i < 0 or j >= len(matrix[0]) or j < 0:
                return 0

            if matrix[i][j] <= prev:
                return 0

            if (i, j) in memo:
                return memo[(i, j)]
            if matrix[i][j] > prev:
                up = recurseDFS(i - 1, j, matrix[i][j])
                down = recurseDFS(i + 1, j, matrix[i][j])
                right = recurseDFS(i, j + 1, matrix[i][j])
                left = recurseDFS(i, j - 1, matrix[i][j])
            res = 1 + max(up, down, right, left)
            memo[(i, j)] = res
            return res
        result = 0
        for row in range(len(matrix)):
            for col in range(len(matrix[0])):
                result = max(recurseDFS(row, col, float('-inf')), result)
            
        return result