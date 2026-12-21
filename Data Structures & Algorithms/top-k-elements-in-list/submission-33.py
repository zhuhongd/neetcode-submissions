class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        bucket = [[] for i in range(len(nums))]

        # bucket = [[1], [2], [3], [], [], []]
        freq = defaultdict(int)

        for i in nums:
            freq[i] += 1
        #freq = {1: 1, 2: 2, 3: 3} / {7: 2}
        for key, freq_val in freq.items():
            bucket[freq_val-1].append(key)
        
        final = []
        for each_bucket in bucket[::-1]:
            if k == 0:
                return final
            for each_num in each_bucket:
                final.append(each_num)
                k -= 1
        return final
            
