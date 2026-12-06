class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_map = {}
        bucket_list = []
        for i in range(len(nums)):
            bucket_list.append([])
        
        for number in nums:
            freq_map[number] = freq_map.get(number, 0) + 1
        
        for number, frequency in freq_map.items():
            bucket_list[frequency-1].append(number)

        # {7:2}
        final = []
        count = 0
        for i in range(len(bucket_list)-1, -1, -1):
            if bucket_list[i] and count != k:
                for number in bucket_list[i]:
                    final.append(number)
                    count += 1
        return final
        # [[6][7][5][][][][]]
        # [5, 5, 5, 6, 7, 7]
        # {5:3, 6:1, 7:2}