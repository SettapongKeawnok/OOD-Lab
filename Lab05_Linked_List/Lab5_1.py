class Node:
    def __init__(self, data, next = None):
        self.data = data
        self.next = next
    
    def __str__(self):
        return str(self.data)

class List:
    def __init__(self,head = None):
        if head == None:
            self.head = self.tail = None
            self.size = 0
        else:
            self.head = head
            t = self.head
            self.size = 1
            while t.next != None: # locating tail & find size
                t = t.next
                self.size += 1
            self.tail = t
    
    def append(self, data):
        p = Node(data)
        if self.head == None:
            self.head = p
        else:
            t = self.head
            while t.next != None :
                t = t.next
            t.next = p
            self.size += 1

    def printList(self):
        p = self.head
        while p != self.tail:
            print(p.data, end=" ")
            p = p.next
        print()

def clear_multiple(linklist):
    seen = []
    prev = None
    current = linklist.head
    count_del = 0
    while current is not None:
        if current.data in seen:
            prev.next = current.next
            current = prev.next
            count_del += 1
        else:
            seen.append(current.data)
            prev = current
            current = current.next
    return count_del

inp = input("Enter Input : ").split(' ')
link_list = List()
for item in inp:
    link_list.append(int(item))
print("Linked list now is ",end='')
link_list.printList()
print(f"there are {clear_multiple(link_list)} duplicates that been remove")
print("Remove duplicates Linked list ",end='')
link_list.printList()