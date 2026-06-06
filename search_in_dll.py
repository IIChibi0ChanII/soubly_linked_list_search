class Node:
    def __init__(self,data):
        self.prev = None
        self.next = None
        self.data = data
class Doubly_linked_list:
    def __init__(self):
        self.head = None
        self.tail = None
    def search(self, value):
        count = 0
        current = self.head
        while current:
            if current.data == value:
                count+=1
            current = current.next
        return f"There are {count} nodes of the given value:{value}"
    

n1 = Node(10)
n2 = Node(20)
n3 = Node(30)
n1.next = n2
n2.prev = n1
n2.next = n3
n3.prev = n2

dll = Doubly_linked_list()
dll.head = n1
dll.tail = n3

print(dll.search(20))