class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1) + len(s2) != len(s3):
            return False

        memo = {}
        def recurse(i, j):
            if i == len(s1) and j == len(s2):
                return True
            
            if (i, j) in memo:
                return memo[(i, j)]
            
            takeS1 = False
            if i < len(s1) and s1[i] == s3[i + j]:
                takeS1 = recurse(i + 1, j)
            
            takeS2 = False
            if j < len(s2) and s2[j] == s3[i + j]:
                takeS2 = recurse(i, j + 1)

            res = takeS1 or takeS2
            memo[(i, j)] = res
            return res
        return recurse(0, 0)