class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        
        res = []
        sol = []
        if not digits:
            return []
        
        mapped = {
            "2" : "abc",
            "3" : "def",
            "4" : "ghi",
            "5" : "jkl",
            "6" : "mno",
            "7" : "pqrs",
            "8" : "tuv",
            "9" : "wxyz",}
        def backtrack(i):
            if i == len(digits):
                res.append(sol[:])
                return

            for j in range(len(mapped[digits[i]])):
                sol.append(mapped[digits[i]][j])
                backtrack(i + 1)
                sol.pop()
                
        backtrack(0)
        return ["".join(i) for i in res]
