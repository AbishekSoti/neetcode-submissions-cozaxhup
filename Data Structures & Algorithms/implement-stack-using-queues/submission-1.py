from collections import deque
class MyStack:

    def __init__(self):
        self.queue1 = deque()
        self.queue2 = deque()

    def push(self, x: int) -> None:
        self.queue1.append(x) # is ok to append

    def pop(self) -> int:
        c = self.queue1.pop()
        return c

    def top(self) -> int:
        q1len = len(self.queue1)
        for i in range(q1len):
            to_add = self.queue1.popleft()
            self.queue2.append(to_add)
        q2len = len(self.queue2)
        topout = to_add
        for i in range(q2len):

            toto_add = self.queue2.popleft()
            self.queue1.append(toto_add)
        return topout

    def empty(self) -> bool:
        if len(self.queue1)==0:
            return True
        else:
            return False
            


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()