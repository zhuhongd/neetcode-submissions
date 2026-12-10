class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strs_dict = {}
        temp = [0] * 26
        for words in strs:
            temp = [0] * 26
            for each_char in words:
                alpha_count = ord(each_char) - ord('a')
                temp[alpha_count] += 1
            if tuple(temp) not in strs_dict:
                strs_dict[tuple(temp)] = [words]
            else:
                strs_dict[tuple(temp)].append(words)
        
        final = []
        for i in strs_dict:
            final.append(strs_dict[i])
        return final