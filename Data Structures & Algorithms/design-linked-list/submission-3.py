class Node:
    
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

class MyLinkedList:

    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

    def get(self, index: int) -> int:
        if (index < 0) or (index >= self.length) or (self.head == None):
            return -1
        else:
            to_get = self.head

            for i in range(index):
                to_get = to_get.next
            
        return to_get.val

    def addAtHead(self, val: int) -> None:
        addition = Node(val, self.head)
        self.length += 1
        self.head = addition

        if addition.next == None:
            self.tail = addition

    def addAtTail(self, val: int) -> None:
        addition = Node(val)

        if self.length > 0:
            self.tail.next = addition
            self.tail = addition
        else:
            self.head = addition
            self.tail = addition

        self.length += 1

    def addAtIndex(self, index: int, val: int) -> None:
        if (index > self.length) or (index < 0):
            return None
        elif index == self.length:
            self.addAtTail(val)
        elif index == 0:
            self.addAtHead(val)
        else:
            addition = Node(val)
            current = self.head

            for i in range(index - 1):
                current = current.next

            addition.next = current.next
            current.next = addition    

            self.length += 1
        
    def deleteAtIndex(self, index: int) -> None:
        if (index >= self.length) or (index < 0):
            return None
        
        if index == 0:
            new_head = self.head.next
            self.head.next = None
            self.head = new_head
            self.length -= 1
            return None
        
        prev = self.head
        to_delete = self.head.next

        for i in range(index - 1):
            prev = prev.next
            to_delete = to_delete.next
        
        prev.next = to_delete.next
        to_delete.next = None

        if prev.next == None:
            self.tail = prev

        self.length -= 1

        if self.length == 0:
            self.tail = None

# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)