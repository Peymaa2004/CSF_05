#Practical Problem Using Stack

class Stack:
    def __init__(self):   
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return None

    def is_empty(self):
        return len(self.items) == 0


def is_balanced(expression):
    stack = Stack()
    pairs = {')': '(', '}': '{', ']': '['}

    for char in expression:
        if char in "({[":
            stack.push(char)
        elif char in ")}]":
            if stack.is_empty() or stack.peek() != pairs[char]:
                return "Not Balanced"
            stack.pop()

    return "Balanced" if stack.is_empty() else "Not Balanced"


# Test cases
print("Input: (a+b)*(c+d)")
print("Output:", is_balanced("(a+b)*(c+d)"))

print("\nInput: (a+b)*(c+d")
print("Output:", is_balanced("(a+b)*(c+d"))