
class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None


class SLL:
    def __init__(self):
        self.head = None

    def append(self, newnode):
        if self.head is None:
            self.head = newnode
        else:
            temp = self.head
            while temp.next:
                temp = temp.next

            temp.next = newnode

    def insert_at_pos(self, newnode, pos):
        if pos == 1:
            newnode.next = self.head
            self.head = newnode
        else:
            temp = self.head
            count = 1

            while temp and count < pos - 1:
                temp = temp.next
                count += 1

            if temp is not None:
                newnode.next = temp.next
                temp.next = newnode
            else:
                print("Invalid position")

    def print(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")


list1 = SLL()

n1 = Node(10)
n2 = Node(20)
n3 = Node(15)

list1.append(n1)
list1.append(n2)
list1.insert_at_pos(n3, 2)

list1.print()
