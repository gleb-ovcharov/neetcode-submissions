class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key=lambda x: x[0])
        results = []
        left, right = intervals[0]
        for i in range(1, len(intervals)):
            if left <= intervals[i][0] <= right:
                if intervals[i][1] > right:
                    right = intervals[i][1]
            else:
                results.append([left, right])
                left, right = intervals[i]

        if not results or results[-1][1] < left:
            results.append([left, right])
        return results



if __name__ == "__main__":
    s = Solution()
    print(s.merge(intervals=[[2,3],[4,5],[6,7],[8,9],[1,10]]))
