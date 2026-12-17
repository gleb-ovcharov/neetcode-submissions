class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 1:
            return 1
        
        count = 0
        left, right = 0, 1
        while right < len(s):
            while left < right and s[right] in s[left:right]:
                left += 1

            count = max(count, right - left + 1)
            right += 1
        return count


if __name__ == '__main__':
    s = Solution()
    print(s.lengthOfLongestSubstring(s=" "))