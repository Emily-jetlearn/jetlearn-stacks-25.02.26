class stack:
    def __init__(self,n):
        self.stack = []
        self.n = n

    def push(self,k):
        if len(self.stack) < self.n:
            self.stack.append(k)
        else:
            print("stack overflow") #stack is full
    
    def pop(self):
        if len(self.stack) == 0:
            print("stack is empty")
        else:
            self.stack.pop(-1) # removes the latest element
        return self.stack.pop() #return the popped item
    
    def top(self):
        if len(self.stack) == 0:
            print("stack is empty")
        else:
            return self.stack[-1] # -1 is the last item in the stack which is at the top
    
    def size(self):
        return len(self.stack) # returns the number of elements in the stack
    
    def display(self):
        print(self.stack) # returns all elements in the stack

s = stack(3)
s.display()
print(f'\n size of stack {s.size()} \n')
s.push(5)
s.display()
print(f'\n size of stack {s.size()} \n')
s.push(10)
s.display()
print(f'\n size of stack {s.size()} \n')
s.push(15)
s.display()
print(f'\n size of stack {s.size()} \n')
s.push(20)
s.display()
print(f'\n size of stack {s.size()} \n')
s.pop()
s.display()
