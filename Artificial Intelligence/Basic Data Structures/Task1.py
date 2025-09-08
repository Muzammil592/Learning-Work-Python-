#Stacck Implementation


class Stack:
    def __init__(self):
        self.stack = []
        
    def push(self, value):
        self.stack.append(value)

    def pop(self):
        if len(self.stack)!=0:
            return self.stack.pop()
        return None  

    def top(self):
        if len(self.stack)!=0:
            return self.stack[-1]
        return None  

    def size(self):
        return len(self.stack)

    def empty(self):
        if len(self.stack) == 0:
            return True
        else:
            return False


stack = Stack()
num=int(input("Enter a number : "))
stack.push(num)
print(stack.top())
print(stack.size())
print(stack.empty())
print(stack.pop())
print(stack.empty())



