class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack_nums = []
        first_num = int(tokens[0])
        for i in range(len(tokens)):
            if tokens[i] not in ["+", "-", "*", "/"]:
                stack_nums.append(tokens[i])
            else:
                second_num = int(stack_nums.pop())
                first_num = int(stack_nums.pop())
                if tokens[i] == "+":
                    first_num += second_num
                elif tokens[i] == "-":
                    first_num -= second_num
                elif tokens[i] == "*":
                    first_num *= second_num
                elif tokens[i] == "/":
                    first_num /= second_num
                stack_nums.append(first_num)
        return int(first_num)