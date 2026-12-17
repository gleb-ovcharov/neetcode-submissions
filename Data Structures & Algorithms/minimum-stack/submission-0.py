class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = []


    def push(self, val: int) -> None:
        self.stack.append(val)        
        if not self.min_stack:
            self.min_stack.append(val)
        else:
            self.min_stack.append(min(val, self.min_stack[-1]))


    def pop(self) -> None:
        self.stack.pop(-1)
        self.min_stack.pop(-1)


    def top(self) -> int:
        return self.stack[-1]


    def getMin(self) -> int:
        return self.min_stack[-1]        


if __name__ == "__main__":
    s = MinStack()
    s.push(1)
    s.push(2)
    s.push(0)

    print(s.getMin())
    s.pop()
    print(s.top())
    print(s.getMin())