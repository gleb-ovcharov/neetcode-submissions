
class Solution:
    def maxArea(self, heights: list[int]) -> int:
        left, right = 0, len(heights) - 1
        mx = 0
        while left < right:
            mx = max(min(heights[left], heights[right]) * (right - left), mx)
            if heights[left] >= heights[right]:
                right -= 1
            else:
                left += 1
        return mx


if __name__ == "__main__":
    s = Solution()
    print(s.maxArea(heights = [2,2,2]

))