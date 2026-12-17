from string import ascii_lowercase, digits

class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        new_s = "".join([l for l in s if l in ascii_lowercase + digits])
        
        for i in range(len(new_s) // 2):
            if new_s[i] != new_s[len(new_s) - i - 1]:
                return False

        return True

if __name__ == "__main__":
    s = Solution()
    print(s.isPalindrome(s = "tab a cat"))