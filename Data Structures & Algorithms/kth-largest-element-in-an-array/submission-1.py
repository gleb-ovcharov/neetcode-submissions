from heapq import heappop, heappush

class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        mx = [-float("inf")] * k
        for num in nums:
            mn = heappop(mx)
            if mn < num:
                heappush(mx, num)
            else:
                heappush(mx, mn)
        
        return mx[0]






if __name__ == "__main__":
    s = Solution()
    print(s.findKthLargest(nums = [2,3,1,1,5,5,4], k = 3
))
