class MyStack:

    def __init__(self):
        self.q1=deque()
        self.q2=deque()
        

    def push(self, x: int) -> None: #ye sab humen revsre karene ke liye queue ko lifo mai banane ke liye  
        #insert into q2
        self.q2.append(x)
        # q1 ke q2 mai dal do
        while self.q1:
            self.q2.append(self.q1.popleft())
        #swap q1 mai q2
        self.q1, self.q2= self.q2, self.q1
        

    def pop(self) -> int:
        return self.q1.popleft()
        

    def top(self) -> int:
        return self.q1[0]
        

    def empty(self) -> bool:
        return len(self.q1)==0

        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()

