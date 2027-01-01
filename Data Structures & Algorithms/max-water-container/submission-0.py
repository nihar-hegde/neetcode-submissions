class Solution:
    def maxArea(self, heights: List[int]) -> int:
        water = 0
        n = len(heights)
        l = 0
        r = n - 1
        while l < r:
            area = (r-l) * min(heights[l],heights[r])
            water = max(area,water)
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1
        return water