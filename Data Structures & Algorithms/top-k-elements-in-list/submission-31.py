class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        bucket = [[] for i in range(len(nums))]
        # [[1], [2], [3], [], [] ,[]]
        freq = defaultdict(int)
        # {1:1, 2:2, 3:3}
        # {7:2}

        for i in nums:
            freq[i] += 1
        
        for v, f in freq.items():
            bucket[f-1].append(v)
        
        final = []
        
        for each_bucket in bucket[::-1]:
            for value in each_bucket:
                if k == 0:
                    return final
                final.append(value)
                k -= 1

        return final