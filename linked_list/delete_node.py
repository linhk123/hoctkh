class Node:
    def __init__(self,value):
        self.value=value
        self.Next=None
class LinkedList:
    def __init__(self):
        self.head=None
        self.tail=None
        
    def add(self,value):
        new_node=Node(value)
        if self.head is None:
            self.head=new_node
            self.tail=new_node
        else:
            self.tail.Next=new_node
            self.tail=new_node
    def delete(self,value):
        if self.head is None:
            return False
        n= self.head
        if n.value==value:
            if n==self.tail:
                self.head=None
                self.tail=None
            else:
                n=n.Next
                self.head=n
            return True
        while n.Next != None and n.Next.value != value:
            n=n.Next
        if n.Next != None:
            if n.Next ==self.tail:
                n.Next=None
                self.tail=n
            n.Next=n.Next.Next
            return True
        return False
my_list=[1,45,60,12]
new_list=LinkedList()
for i in my_list:
    new_list.add(i)
    
n=int(input("Nhập n: "))  
if new_list.delete(n):
    print(n,"đã được xóa khỏi danh sách")
else:    print(n,"không có trong danh sách")        