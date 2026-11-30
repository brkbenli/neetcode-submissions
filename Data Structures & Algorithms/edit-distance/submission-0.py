class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        
        memo = {}
        def recurse(i, j):
            if i == len(word1):
                return len(word2) - j

            if j == len(word2):
                return len(word1) - i

            if (i, j) in memo:
                return memo[(i, j)]

            if word1[i] == word2[j]:
                res = recurse(i + 1, j + 1)
            else:
                insert = 1 + recurse(i, j + 1)
                delete = 1 + recurse(i + 1, j)
                replace = 1 + recurse(i + 1, j + 1)

                res = min(insert, delete, replace)
            memo[(i, j)] = res
            return res
        return recurse(0, 0)