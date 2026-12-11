class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_water = 0

        i = 0
        j = len(heights) - 1

        while i < j:
            mf = min(heights[i], heights[j]) * (j-i)
            max_water = max(max_water, mf)
            if heights[i] < heights[j]:
                i = i + 1
            else:
                j = j - 1
        return max_water

