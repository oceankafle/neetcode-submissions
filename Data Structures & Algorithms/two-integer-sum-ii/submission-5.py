class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # sorted 2sum 

        l, r = 0, len(numbers) - 1


        while l <= r:
            addedNumber = numbers[l] + numbers[r]

            if addedNumber == target:
                return [l + 1, r + 1]
            elif addedNumber < target:
                l += 1
            else:
                r -= 1
            
        return -1 