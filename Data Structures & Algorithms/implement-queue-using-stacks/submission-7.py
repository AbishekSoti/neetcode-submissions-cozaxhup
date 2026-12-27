class MyQueue:

    def __init__(self):
        self.stack1 = list()
        self.stack2 = list()
        
    def push(self, x: int) -> None:
        self.stack1.append(x)

    def pop(self) -> int:
        if self.stack2:
            return self.stack2.pop()

        else:
            stack1len = len(self.stack1)-1
            for i in range(0,stack1len):
                peak_out = self.stack1.pop()
                self.stack2.append(peak_out)
            
            peak_out = self.stack1.pop()
            return peak_out
                

    def peek(self) -> int:
        # when we peek everythign goes to stack2 order reversed. so we should always peek stack2 first, if stack 2 is empty, put everything on stack 2, read.
        if self.stack2:
            return self.stack2[-1]
        else:   
            stack1len = len(self.stack1)
            for i in range(0,stack1len):
                peak_out = self.stack1.pop()
                self.stack2.append(peak_out)
            return peak_out
        
    def empty(self) -> bool:
        if self.stack2:
            return not self.stack2
        else:
            return not self.stack1
# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()