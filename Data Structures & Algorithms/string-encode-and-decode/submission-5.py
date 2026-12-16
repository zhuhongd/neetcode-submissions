class Solution:

    def encode(self, strs: List[str]) -> str:
        final = ""
        for each_word in strs:
            temp = ""
            num = len(each_word)
            temp = str(num) + "." + each_word
            final += temp
        return final
        
        "5.Hello5.World"
    def decode(self, s: str) -> List[str]:
        final = []
        pointer_i = 0
        while pointer_i < len(s):
            pointer_j = pointer_i
            temp = ""
            while s[pointer_j] != ".":
                temp += s[pointer_j]
                pointer_j += 1
                value = int(temp)
            start = pointer_j + 1
            final.append(s[start:start+value])
            pointer_i = start + value

        return final 