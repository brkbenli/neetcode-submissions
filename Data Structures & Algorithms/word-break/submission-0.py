class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        
        memo = {}
        words = set(wordDict)
        def recurse(i):
            if i == len(s):
                return True
            if i in memo:
                return memo[i]

            for j in range(i + 1, len(s) + 1):
                word = s[i:j]
                
                if word in words:
                    if recurse(j):
                        memo[i] = True
                        return True
            memo[i] = False
            return False
        return recurse(0)
                