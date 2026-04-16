class Node:
    def __init__(self,value):
        self.value=value
        self.Next=None
class LinkedList:
    def __init__(self):
        self.head=None
        self.tail=None
    def add(self,value):
        new_node= Node(value)
        if self.head is None:
            self.head=new_node
            self.tail=new_node
        else:
            self.tail.Next=new_node
            self.tail=new_node
    def reverse(self):
        prev = None
        curr = self.head
        while curr:
            next_node = curr.Next
            curr.Next = prev
            prev = curr
            curr = next_node
        self.head, self.tail = self.tail, self.head
    def print_list(self):
        curr = self.head
        while curr:
            print(curr.value,end=" => ")
            curr = curr.Next    
my_list=[1,45,60,12]
new_list=LinkedList()
for i in my_list:
    new_list.add(i)
print("Danh sách ban đầu:")
new_list.print_list()
new_list.reverse()
print("\nDanh sách sau khi đảo ngược:" )
new_list.print_list()
