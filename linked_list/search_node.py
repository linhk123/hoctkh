class Node:
    def __init__ (self,value):
        self.value = value
        self.next =None
class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
    def add(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next= new_node
            self.tail= new_node
    def print_list(self):
        cur = self.head
        while cur:
            print(cur.value,end=" => ")
            cur = cur.next
    def search (self,value):
        n= 0
        n=self.head
        while n is not None:
            if n.value == value:
                return True
            n = n.next
        if n is None:
            return False
my_list = [1,45,60,12]
n=int(input("Nhập n: "))
new_list = LinkedList()
for i in my_list:
    new_list.add(i)
if new_list.search(n):
    print(n,"có trong danh sách")
else:    print(n,"không có trong danh sách")