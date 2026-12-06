class Solution:
    def topKFrequent(self, nums: List[int], k: int)-> List[int]:
        bucketlist = []  #[[],[],[],[],[]] , [0, 7, 0, 0, 0, 0, 0]

        for i in range(len(nums)):
            bucketlist.append([])

        occur = {}  #{1:1, 2:2, 3:3}  {7: 2}
        counter = k
        final = []
        for i in nums:
            occur[i] = occur.get(i, 0) + 1
        
        for keys in occur:
            bucketlist[occur[keys]-1].append(keys)
        
        print(bucketlist)
        print(occur)
        # a = [1,2]
        for value in range(len(bucketlist)-1, -1, -1):
            # a.append(value)
            for each_element in bucketlist[value]:
                # if each_element != 0:
                final.append(each_element)
                counter -= 1
                if counter == 0:
                    return final
        # return a
        # return final
