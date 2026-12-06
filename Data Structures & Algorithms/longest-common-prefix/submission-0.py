class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        temp = [len(strs[0]), 0]  #first value is the longest value
        for i in range(len(strs)):
            if len(strs[i]) <= temp[0]:
                temp[0] = len(strs[i])
                temp[1] = strs[i]

        final = ""
        pointer = 0
        for i in range(len(temp[1])):
            for words in strs:
                if temp[1][i] != words[i]:
                    return final[0:pointer]
            final += temp[1][i]
            pointer += 1
        return final
                
# tmep = [3, "bag"]
#  strs = ["bag","bags","bask","band"]