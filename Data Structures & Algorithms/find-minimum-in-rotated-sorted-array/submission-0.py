class Solution:
    def findMin(self, nums: list[int]) -> int:
        left, right = 0, len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] <= nums[right]:
                right = mid
            elif nums[mid] >= max(nums[left], nums[right]):
                left = mid + 1

        return nums[left]


if __name__ == "__main__":
    s = Solution()
    print(s.findMin(nums = [4,5,0,1,2,3]
))