
class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, val):
        if not self.stack:
            smallest = val
        else:
            smallest = min(val, self.stack[-1][1])

        self.stack.append((val, smallest))

    def pop(self):
        return self.stack.pop()[0]

    def top(self):
        return self.stack[-1][0]

    def getMin(self):
        return self.stack[-1][1]


s = MinStack()
s.push(-2)
s.push(0)
s.push(-3)

print(s.getMin())
s.pop()
print(s.top())
print(s.getMin())
