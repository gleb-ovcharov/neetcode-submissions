class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        for t in tokens:
            if t.isdigit() or t[1:].isdigit():
                stack.append(int(t))
            else:
                left, right = stack.pop(-2), stack.pop(-1)
                if t == "+":
                    stack.append(left + right)
                elif t == "*":
                    stack.append(left * right)
                elif t == "/":
                    stack.append(int(left / right))
                else:
                    stack.append(left - right)

        return stack[0]


if __name__ == "__main__":
    s = Solution()
    print(s.evalRPN(tokens=["10","6","9","3","+","-11","*","/","*","17","+","5","+"]))