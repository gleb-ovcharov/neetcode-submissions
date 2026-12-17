class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left, right = 0, len(numbers) - 1
        while left < right:
            s = numbers[left] + numbers[right]
            if s == target:
                return [left + 1, right + 1]
            elif s > target:
                right -= 1
            elif s < target:
                left += 1
        



if __name__ == "__main__":
    s = Solution()
    print(s.twoSum(numbers = [1,2,3,4], target = 3

))