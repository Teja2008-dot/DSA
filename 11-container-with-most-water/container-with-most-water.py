class Solution:
    def maxArea(self, height: list[int]) -> int:
        area = 0
        i, j = 0, len(height) - 1
        h = max(height)
        while area < h * (j - i):
            area = max(area, (j - i) * min(height[i], height[j]))
            if height[i] <= height[j]:
                i += 1
            else:
                j -= 1
        return area
        