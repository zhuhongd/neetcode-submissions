class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        final_hash_map = {}
        final = [0] * 26
        fi_final = []
        # [1, 0, 1, ..., 0]
        for word in strs:
            for char in word:
                index = ord(char) - ord("a")
                final[index] += 1
            if tuple(final) not in final_hash_map:
                final_hash_map[tuple(final)] = [word]
            else:
                final_hash_map[tuple(final)].append(word)
            final = [0] * 26
        
        for each_words in final_hash_map:
            fi_final.append(final_hash_map[each_words])
        
        return fi_final