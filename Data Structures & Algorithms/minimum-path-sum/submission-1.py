class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        
        memo = {}
        def recurse(i, j):
            if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]):
                return float('inf')
            if (i, j) == (len(grid) - 1, len(grid[0]) - 1):
                return grid[i][j]
            if (i, j) in memo:
                return memo[(i, j)]
            down = recurse(i + 1, j) + grid[i][j]
            right = recurse(i, j + 1) + grid[i][j]
            
            res = min(down, right)
            memo[(i, j)] = res
            return res
        return recurse(0, 0)