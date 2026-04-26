#Task 1: Implement a Stack

class Stack:                            #Writing a Python program to implement a stack using a list.
    def __init__(self):   
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        else:
            return "Stack is empty"

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        else:
            return "Stack is empty"

    def is_empty(self):
        return len(self.items) == 0

    def display(self):
        return self.items


stack = Stack()

stack.push(10)
stack.push(20)
stack.push(30)

print("Stack after pushing elements:")
print(stack.display())

print("Top element:", stack.peek())

print("Popped element:", stack.pop())

print("Stack after popping:")
print(stack.display())


