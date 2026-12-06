class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        official = []
        for i in tokens:
            if i == "+":
                a, b = official.pop(), official.pop()
                official.append(b + a)
            elif i == "-":
                a, b = official.pop(), official.pop()
                official.append(b - a)
            elif i == "*":
                a, b = official.pop(), official.pop()
                official.append(b * a)
            elif i == "/":
                a, b = official.pop(), official.pop()
                official.append(int(b / a))
            else:
                official.append(int(i))
        
        return int(official[0])