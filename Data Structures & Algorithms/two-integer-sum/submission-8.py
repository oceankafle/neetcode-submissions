class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mapping = {}

        # nums = [3, 4, 5, 6]

        for idx, val in enumerate(nums): # 1, 4
            difference = target - val # 7 - 4 = 3

            if difference in mapping:
                return [mapping[difference], idx]
            
            mapping[val] = idx # {3: 0, }
        
        return -1