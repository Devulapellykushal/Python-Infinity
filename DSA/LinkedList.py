class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class LinkedList:
    # Function to initialize head
    def __init__(self):
        self.head = None
    # function to print linkedlist
    def print_list(self):
        current=self.head
        while current:
            print(current.data,end="-->")
            current=current.next
        print("None")



ll=LinkedList()
ll.head=Node(1)
second=Node(2)
third=Node(3)
forth=Node(4)

ll.head.next=second
second.next=third
third.next=forth
ll.print_list()