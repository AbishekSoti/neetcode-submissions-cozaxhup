from collections import deque

class MinStack:

    def __init__(self):
        
        self.minstack = []
        self.min_value_list = []

    def push(self, val: int) -> None:
        self.minstack.append(val)

        if len(self.min_value_list)!= 0:
            if self.min_value_list[-1] > val:
                self.min_value_list.append(val)
            else:
                self.min_value_list.append(self.min_value_list[-1])
            
        else:
             self.min_value_list.append(val)


    def pop(self) -> None:
        self.min_value_list.pop()
        return self.minstack.pop()
        
    def top(self) -> int:
        return self.minstack[-1]

    def getMin(self) -> int:
        return self.min_value_list[-1]
        
