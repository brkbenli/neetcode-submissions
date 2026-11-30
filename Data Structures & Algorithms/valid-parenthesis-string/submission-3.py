class Solution:
    def checkValidString(self, s: str) -> bool:
        
        stack = []
        stars = []
        for i in range(len(s)):
            if s[i] == ")":
                if not stack and not stars:
                    return False
                if stack:
                    stack.pop()
                else:
                    stars.pop()
            elif s[i] == "(":
                stack.append(i)
            else:
                stars.append(i)
        while stack and stars:
            if stack[-1] > stars[-1]:
                return False
            stack.pop()
            stars.pop()

        return True if not stack else False
        
