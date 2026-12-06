class Solution:
    def isValid(self, s: str) -> bool: 
        stack = []   #[ '(', '(', ')' ]
        matchdict = {')': '(', '}': '{', ']': '['}  
        for i in s:
            if i in matchdict:
                if len(stack) != 0 and stack[-1] == matchdict[i]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)

        return len(stack) == 0