class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        skip = None
        if target % 2 == 0:
            for i in range(len(numbers)):
                if numbers[i] == target // 2:
                    if skip is None:
                        skip = i
                    else:
                        return [skip + 1, i + 1]


        for i in range(len(numbers)):
            if i == skip:
                continue

            value = target - numbers[i]
            j = binary_search(numbers, value)
            if j != -1:
                return [i + 1, j + 1]


def binary_search(a, x):
    l, r = 0, len(a)
    while l < r:
        m = (l + r) // 2
        if x < a[m]:
            r = m
        elif a[m] < x:
            l = m + 1
        else:
            return m
    return -1


if __name__ == "__main__":
    s = Solution()
    print(s.twoSum(numbers = [1,2,3,4, 5, 5, 10], target = 10
))