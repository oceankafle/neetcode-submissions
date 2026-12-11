class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxAmount = 0

        l, r = 0, len(heights) - 1

        while l < r:
            length = (r - l) * (min(heights[l], heights[r]))
            maxAmount = max(maxAmount, length)

            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1
        
        return maxAmount
            


