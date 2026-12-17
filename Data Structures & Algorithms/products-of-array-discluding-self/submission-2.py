class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        left_product, right_product = [1] * len(nums), [1] * len(nums)
        finaly_product = [1] * len(nums)

        left_product[0], right_product[-1] = nums[0], nums[-1]
        for i in range(1, len(nums) - 1):
            left_product[i] = left_product[i - 1] * nums[i]
        for i in range(len(nums) - 2, 0, -1):
            right_product[i] = right_product[i + 1] * nums[i]

        finaly_product[0], finaly_product[-1] = right_product[1], left_product[-2]
        for i in range(1, len(nums) - 1):
            finaly_product[i] = left_product[i - 1] * right_product[i + 1]
        return finaly_product
        
if __name__ == "__main__":
    s = Solution()
    print(s.productExceptSelf(nums = [-1,0,1,2,3]))
            