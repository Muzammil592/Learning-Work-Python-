class PriorityQueue:
    def __init__(self):
        self.queue = []

    def enqueue(self, value, priority):
        self.queue.append((value, priority))
        self.queue.sort(key=lambda x: x[1], reverse=False)

    def dequeue(self):
        if not self.empty():
            return self.queue.pop(0)[0]
        return None

    def peek(self):
        if not self.empty():
            return self.queue[0][0]
        return None

    def empty(self):
        return len(self.queue) == 0

    def size(self):
        return len(self.queue)

priorityqueue = PriorityQueue()
priorityqueue.enqueue(5,4)
priorityqueue.enqueue(1,2)
priorityqueue.enqueue(10,1)
priorityqueue.enqueue(21,3)

print(priorityqueue.size())
print(priorityqueue.peek())
print(priorityqueue.dequeue())
print(priorityqueue.dequeue())
print(priorityqueue.dequeue())
print(priorityqueue.empty())
print(priorityqueue.dequeue())
print(priorityqueue.dequeue())