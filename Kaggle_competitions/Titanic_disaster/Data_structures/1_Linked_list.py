from rich import print

class Node:
    def __init__(self, data):
        self.data = data
        self.ref = None

class Linked_list(Node):
    def __init__(self):
        self.head = None

    def traverse_list(self):
        if self.head == None:
            print("Linked List is empty")
        else:
            n = self.head
            while n is not None:
                print(n.data, "-->", end = " ")
                n = n.ref

L1 = Linked_list()
print(f"Status of the Linked List is: {L1.traverse_list()}")
L1.Node(23)



