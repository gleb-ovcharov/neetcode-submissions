class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        replay = {"}": "{", "]": "[", ")": "("}

        for x in s:
            if x in "{[(":
                stack.append(x)
            elif not stack:
                return False
            elif replay[x] != stack.pop(-1):
                return False
        
        if stack:
            return False

        return True

if __name__ == "__main__":
    s = Solution()
    print(s.isValid(s = "]]"))