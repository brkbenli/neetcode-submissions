class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        if len(s) < len(t):
            return 0

            
        memo = {}
        def recurse(i, j):
            if j == len(t):
                return 1
            if i == len(s):
                return 0
            if i >= len(s) or j >= len(t):
                return 0
            if (i, j) in memo:
                return memo[(i, j)]
            take = 0
            if s[i] == t[j]:
                # take
                take = recurse(i + 1, j + 1)
                # skip
            skip = recurse(i + 1, j)

            res = take + skip
            memo[(i, j)] = res
            return res
        return recurse(0, 0)