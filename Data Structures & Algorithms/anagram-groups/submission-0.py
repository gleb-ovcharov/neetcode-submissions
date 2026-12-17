from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        words = defaultdict(list)
        
        for word in strs:
            s = tuple(sorted(word))
            words[s].append(word)


        results = []
        for key in words:
            results.append(words[key])

        return results


if __name__ == "__main__":
    s = Solution()
    print(s.groupAnagrams(strs = [""]
))