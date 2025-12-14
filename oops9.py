class Stack():
    def __init__(self,size):
        self.size = size
        self.stack = []
    def push(self,data):
        if len(self.stack) < self.size:
            self.stack.append(data)
            self.print__details()
        else:
            print("You have reached the size limit.Cannot append any more values.")
    def pop(self):
        if len(self.stack) != 0:
            self.stack.pop()
            self.print__details()
        else:
            print("No more values to pop.")
    def print__details(self):
        print(self.stack)
    def clear(self):
        self.stack = []
s1 = Stack(7)
s1.push(3)
s1.push(9)
s1.push(6)
s1.push(1)
s1.push(2)
s1.push(5)
s1.push(8)
s1.pop()
s1.pop()
s1.pop()
s1.pop()
s1.pop()
s1.pop()