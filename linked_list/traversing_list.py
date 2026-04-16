class Node:
    def __init__(self,value):
        self.value= value
        self.Next=None
class LinkedList:
    def __init__(self):
        self.head=None
        self.tail=None
    def add(self,value):
        new_node = Node(value)
        if self.head==None:
            self.head=new_node
            self.tail=new_node
        else:
            self.tail.Next = new_node
            self.tail = new_node
    def traversing(self):
        n=self.head
        while n is not None:
            print(n.value,end=" => ")
            n=n.Next
my_list=[1,45,60,12]
new_list=LinkedList()
for i in my_list:
    new_list.add(i)
new_list.traversing()
