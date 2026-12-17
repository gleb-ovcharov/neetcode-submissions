class Solution:
    def hasDuplicate(self, nums: list[int]) -> bool:
        return len(set(nums)) != len(nums)


if __name__ == "__main__":
    s = Solution()
    print(s.hasDuplicate([1, 2, 3, 4]))