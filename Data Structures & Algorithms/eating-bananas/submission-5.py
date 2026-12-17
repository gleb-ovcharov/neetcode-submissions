from math import ceil

class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        def hours(k):
            return sum(ceil(p / k) for p in piles)

        left, right = 1, max(piles)
        while left < right:
            mid = (left + right) // 2
            if hours(mid) <= h:   # успевает → ответ mid или меньше
                right = mid
            else:                 # не успевает → нужна скорость больше
                left = mid + 1
        return left


if __name__ == "__main__":
    s = Solution()
    print(s.minEatingSpeed([3,6,7,11], h = 8,))
    print(s.minEatingSpeed(piles = [1,4,3,2], h = 9))
    print(s.minEatingSpeed(piles = [25,10,23,4], h = 4))
