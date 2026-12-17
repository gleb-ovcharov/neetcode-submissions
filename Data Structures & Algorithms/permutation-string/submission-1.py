from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)
        
        c1 = Counter(s1)
        c2 = Counter(s2[:k])
        if c1 == c2:
            return True
        
        for i in range(k, len(s2)):
            if c2[s2[i - k]] == 1:
                del c2[s2[i - k]]
            else:
                c2[s2[i - k]] -= 1

            c2[s2[i]] = c2.get(s2[i], 0) + 1
        

            if c2 == c1:
                return True

        return False


if __name__ == "__main__":
    s = Solution()
    print(s.checkInclusion(s1="adc", s2="dcda"
))