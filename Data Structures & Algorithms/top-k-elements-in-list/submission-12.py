class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_map = {}
        for num in nums:
            if num in freq_map:
                freq_map[num] += 1
            else:
                freq_map[num] = 1

        result = []
        temp_number = 0
        max_key = 0
        for number_of_loops in range(k):
            for i in freq_map:
                if freq_map[i] > temp_number:
                    temp_number = freq_map[i]
                    max_key = i
            result.append(max_key)
            freq_map.pop(max_key)
            temp_number = 0
        return result