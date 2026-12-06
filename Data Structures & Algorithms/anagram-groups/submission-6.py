class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        final = {}
        for i in strs:
            temp = [0] * 26
            for char in i:
                temp[ord(char) - ord('a')] += 1
            if tuple(temp) not in final:
                final[tuple(temp)] = [i]
            else:
                final[tuple(temp)].append(i)
        
        
        return [final[i] for i in final]