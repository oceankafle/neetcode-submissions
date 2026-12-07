class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # create a dictionary tracking num freq
        # dict = {1: 1, 2: 4, 3: 2}

        numFreq = {}
        res = [[] for i in range(len(nums) + 1)]
        final = []

        for num in nums:
            numFreq[num] = numFreq.get(num, 0) + 1
        
        # create an array of len(nums) and rank in order of freq based on idx 
        # res = [[], [1], [3], [], [2], [], []]
        
        for key, value in numFreq.items():
            res[value].append(key)
        
        #print(res)
        for i in range(len(res)-1, -1, -1):
            for item in res[i]:
                if len(final) < k:
                    final.append(item)
                else:
                    return final
        return final

