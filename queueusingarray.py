class Queue:
    def __init__(self):
        self.queue = []

    # Enqueue
    def enqueue(self, val):
        self.queue.append(val)

    # Dequeue
    def dequeue(self):
        if self.isEmpty():
            print("Queue Underflow")
            return -1
        return self.queue.pop(0)

    # Front
    def front(self):
        if self.isEmpty():
            return -1
        return self.queue[0]

    # Rear
    def rear(self):
        if self.isEmpty():
            return -1
        return self.queue[-1]

    # Is Empty
    def isEmpty(self):
        return len(self.queue) == 0

    # Is Full
    def isFull(self):
        return False

    # Size
    def size(self):
        return len(self.queue)

    # Search / Contains
    def contains(self, key):
        return key in self.queue

    # Display
    def display(self):
        if self.isEmpty():
            print("Queue is Empty")
        else:
            print(*self.queue)

    # Reverse Queue
    def reverse(self):
        self.queue.reverse()

    # Merge Two Queues
    def merge(self, q2):
        q3 = Queue()
        q3.queue = self.queue + q2.queue
        return q3


# ---------------- Driver Code ----------------

q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.enqueue(40)
q.enqueue(50)

print("Queue:")
q.display()

print("Dequeued:", q.dequeue())

print("Front:", q.front())
print("Rear:", q.rear())

print("Contains 30:", q.contains(30))
print("Contains 100:", q.contains(100))

print("Size:", q.size())

print("Reverse Queue:")
q.reverse()
q.display()

q2 = Queue()
q2.enqueue(60)
q2.enqueue(70)
q2.enqueue(80)

print("Second Queue:")
q2.display()

q3 = q.merge(q2)

print("Merged Queue:")
q3.display()