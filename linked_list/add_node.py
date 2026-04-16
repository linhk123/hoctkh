#list=[1,45,60,12]
#n=int(input("Nhập n: "))
#def add_node(list,n):
  #  if list[0] == null :
   #     list[0]=n
  #  else:
      #  x=len(list)
  #      n=list[x]
   # return list
#print(add_node(list,n))

## chữa bài
class Node: 
    def __init__(self,value):
        self.value = value
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
        self.tail =None
    def add(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else: 
            self.tail.next = new_node
            self.tail = new_node
    def print_list(self):
        cur = self.head
        while cur:
            print (cur.value,end=" => ")
            cur = cur.next
my_List=[1,45,60,12]
n=int(input("Nhập n: "))
new_list=LinkedList()
for i in my_List:
    new_list.add(i)

new_list.add(n)
new_list.print_list()
