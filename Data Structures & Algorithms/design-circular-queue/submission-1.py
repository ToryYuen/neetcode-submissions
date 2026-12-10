class ListNode:
    def __init__(self, val, next, prev):
        self.val = val
        self.next = next
        self.prev = prev

class MyCircularQueue:

    def __init__(self, k: int):
        self.head = ListNode(0, None, None)
        self.rear = ListNode(0, self.head, self.head)
        self.head.next = self.rear
        self.head.prev = self.rear
        self.space = k

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False
        
        curr = ListNode(value, self.rear, self.rear.prev)
        self.rear.prev.next = curr
        self.rear.prev = curr
        self.space -= 1
        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False

        self.head.next = self.head.next.next
        self.head.next.prev = self.head
        self.space += 1
        return True

    def Front(self) -> int:
        if self.isEmpty():
            return -1
        return self.head.next.val    

    def Rear(self) -> int:
        if self.isEmpty():
            return -1
        return self.rear.prev.val

    def isEmpty(self) -> bool:
        return self.head.next == self.rear

    def isFull(self) -> bool:
        return self.space == 0


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.r()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()