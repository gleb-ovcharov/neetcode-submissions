class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)):
            search = target - nums[i]
            for j in range(i + 1, len(nums)):
                if nums[j] == search:
                    return [i, j]

if __name__ == "__main__":
    s = Solution()
    print(s.twoSum(nums = [4,5,6], target = 10
))