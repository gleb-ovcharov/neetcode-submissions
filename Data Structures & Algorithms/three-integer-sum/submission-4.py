
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        results = set()
        nums0 = sorted(nums)
        for k in range(len(nums0) - 2):
            i, j = k + 1, len(nums0) - 1
            target = -nums0[k]
            while i < j:
                if nums0[i] + nums0[j] == target:
                    results.add((nums0[k], nums0[i], nums0[j]))
                    j -= 1
                elif nums0[i] + nums0[j] > target:
                    j -= 1
                else:
                    i += 1

        return list(map(list, results))



if __name__ == "__main__":
    s = Solution()
    print(s.threeSum(nums = [0,0,0]



))