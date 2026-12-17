class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if not nums:
            return 0
        
        unique = set(nums)
        mx = 1

        while unique:
            x = unique.pop()
            count = 1

            r = x
            while r + 1 in unique:
                unique -= {r + 1}
                r += 1
                count += 1

            l = x
            while l - 1 in unique:
                unique -= {l - 1}
                l -= 1
                count += 1

            mx = max(mx, count)

        return mx

if __name__ == "__main__":
    s = Solution()
    print(s.longestConsecutive(nums = []

))