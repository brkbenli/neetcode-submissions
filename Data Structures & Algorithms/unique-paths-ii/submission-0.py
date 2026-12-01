class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        
        memo = {}
        goalRow = len(obstacleGrid)
        goalCol = len(obstacleGrid[0])
        def recurse(i, j):
            if i >= goalRow or i < 0 or j >= goalCol or j < 0 or obstacleGrid[i][j] == 1:
                return 0
            if (i, j) == (goalRow - 1, goalCol - 1):
                return 1
            if (i, j) in memo:
                return memo[(i, j)]
                
            down = recurse(i + 1, j)
            right = recurse(i, j + 1)
            res = down + right
            memo[(i, j)] = res
            return res
        return recurse(0, 0)