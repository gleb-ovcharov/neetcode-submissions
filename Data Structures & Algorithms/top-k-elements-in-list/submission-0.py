from collections import Counter


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = Counter(nums)

        return [value[0] for value in count.most_common(k)]


if __name__ == "__main__":
    s = Solution()
    print(s.topKFrequent(nums = [7,7], k = 1))