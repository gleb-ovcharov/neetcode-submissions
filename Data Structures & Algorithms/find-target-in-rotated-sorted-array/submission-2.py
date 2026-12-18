class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] < nums[right]:
                right = mid
            elif nums[left] > max(nums[right], nums[mid]):
                left = mid
            else:
                left = mid + 1


        if nums[left] <= target <= nums[len(nums) - 1]:
            res = self.bin_search(nums[left:], target)
            return res + left if res != -1 else -1
        elif left > 0 and nums[0] <= target <= nums[left - 1]:
            return self.bin_search(nums[:left], target)

        return -1


    def bin_search(self, nums, target):
        left, right = 0, len(nums)
        while left < right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid
        return -1


if __name__ == "__main__":
    s = Solution()
    print(s.search(nums = [3,5,6,0,1,2], target = 4

))