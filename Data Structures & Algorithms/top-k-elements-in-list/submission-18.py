class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # bucket = [[]] * len(nums) # This is WRONG, you will have the list as the same object

        bucket = [[] for _ in range(len(nums))]
        temp_dict = {}
        # {1:1, 2:2, 3:3, 4:3}
        final = []
        for i in nums:
            temp_dict[i] = temp_dict.get(i, 0) + 1
        
        # [[1],[2],[3, 4],[],[]]
        for i in temp_dict:
            bucket[temp_dict[i]-1].append(i)
        
        count = k
        for i in range(len(bucket)-1, -1, -1):
            for y in bucket[i]:
                if type(y) is int:
                    final.append(y)
                    count -= 1
                if count == 0:
                    return final
