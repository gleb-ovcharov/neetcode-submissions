class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        stack = [temperatures[0]]
        stack_index = [0]

        days = [0] * len(temperatures)
        for i in range(1, len(temperatures)):
            while stack and stack[-1] < temperatures[i]:
                days[stack_index[-1]] = i - stack_index[-1]
                stack.pop()
                stack_index.pop()

            stack.append(temperatures[i])
            stack_index.append(i)

        for i in stack_index:
            days[i] = 0

        return days


if __name__ == "__main__":
    s = Solution()
    print(s.dailyTemperatures(temperatures = [30,38,30,36,35,40,28]

))