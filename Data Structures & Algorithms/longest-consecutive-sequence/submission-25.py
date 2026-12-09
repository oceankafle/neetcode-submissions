class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # doesn't have to be consecutive in the nums arr
        # has to be exactly +1 from last elem it saw though 

        best = 0
        seen = set(nums)

        for num in nums:
            if (num - 1) not in seen:
                length = 1

                while (length + num) in seen:
                    length += 1
                best = max(best, length)
            

        return best

        