class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, value):
        self.queue.append(value)

    def dequeue(self):
        if len(self.queue)!=0:
            return self.queue.pop(0)
        return None 

    def front(self):
        if len(self.queue)!=0:
            return self.queue[0]
        return None  

    def rear(self):
        if len(self.queue)!=0:
            return self.queue[-1]
        return None 

    def empty(self):
        return len(self.queue) == 0

    def size(self):
        return len(self.queue)

queue = Queue()
number=int(input("Enter a number : "))
queue.enqueue(number)
number=int(input("Enter a number : "))
queue.enqueue(number)
print(queue.size())
print(queue.empty())
queue.dequeue()
queue.dequeue()
print(queue.empty())
