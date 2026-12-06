class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        final_dict = {}
        final_list = []
        for words in strs:
            count = [0] * 26
            #[0,0,0,0,0,0...] -> [1,0,1,0,....,1,0].
            for chars in words:
                count[ord(chars) - ord('a')] += 1
            if tuple(count) not in final_dict:
                final_dict[tuple(count)] = [words]
            else:
                final_dict[tuple(count)].append(words)
        
        for values in final_dict:
            final_list.append(final_dict[values])
        
        return final_list
