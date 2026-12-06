class Solution:

    def encode(self, strs: List[str]) -> str:
        final = ""
        for i in strs:
            final += str(len(i)) + "#" + i
        return final

    def decode(self, s: str) -> List[str]:
        # "4#neet4#code4#love3#you"
        final = []
        pound_pointer = 0
        number_pointer = 0
        while pound_pointer < len(s):
            pound_pointer += 1
            if s[pound_pointer] == "#":
                number = int(s[number_pointer:pound_pointer])
                # print(number)
                word = s[pound_pointer+1:number+pound_pointer+1]
                # print(word)
                final.append(word)
                # print(final)
                pound_pointer += len(word) + 1 
                # print(pound_pointer)
                number_pointer = pound_pointer
                # print(number_pointer)
        return final