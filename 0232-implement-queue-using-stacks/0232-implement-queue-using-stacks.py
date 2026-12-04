class MyQueue:

    def __init__(self):
        self.st1=deque()
        self.st2=deque()
        

    def push(self, x: int) -> None:
        #s1 ke sare s2 mai stack mai append
        while self.st1:
            topele = self.st1[-1]
            self.st1.pop()
            self.st2.append(topele)
        #element add to st1
        self.st1.append(x)
        #s2 ko s1 mai daldo
        while self.st2:
            topele = self.st2[-1]
            self.st2.pop()
            self.st1.append(topele)
        

    def pop(self) -> int:
        return self.st1.pop()

        

    def peek(self) -> int:
        return self.st1[-1]

        

    def empty(self) -> bool:
        return len(self.st1)==0
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()