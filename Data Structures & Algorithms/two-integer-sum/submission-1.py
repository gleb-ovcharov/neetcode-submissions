
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        history = {}
        for i, value in enumerate(nums):
            if target - value in history:
                return [history[target - value], i]
            history[value] = i


if __name__ == "__main__":
    s = Solution()
    print(s.twoSum(nums = [3,4,5,6], target = 7
))