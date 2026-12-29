class Solution:
    def isValid(self, s: str) -> bool:
        backets = {"]":"[", ')': '(', "}": "{"}
        stack = []
        if len(s) % 2 == 1:
            return False 

        for i in s:
            if i not in backets:
                stack.append(i)
            else:
                if len(stack) == 0 or stack.pop() != backets[i]:
                    return False

                # check = stack.pop()
                
                # if check != backets[i]:
                #     return False

        return len(stack) == 0
            


        