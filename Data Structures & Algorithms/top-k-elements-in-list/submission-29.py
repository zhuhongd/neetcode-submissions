class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # bucket sort, put in frequency [0, 1 (meaning appear once), 2 ..]
        freq = defaultdict(int)
        for each_number in nums:
            freq[each_number] += 1 
        
        bucket_sort_lst = [[] for i in range(len(nums))]

        # [ [1], [2], [3], [], [], []]
        for n, frequncies in freq.items():
            bucket_sort_lst[frequncies-1].append(n)

        count = k
        final = []
        for i in bucket_sort_lst[::-1]:
            if len(i) != 0:

                for everynum in i:
                    if count == 0:
                        return final
                    else:
                        final.append(everynum)
                        count -= 1
        return final