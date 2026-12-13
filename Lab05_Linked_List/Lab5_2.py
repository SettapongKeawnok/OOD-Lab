class LinkedList:
    class Node:
        def __init__(self, data, next = None):
            self.data = data
            self.next = next
    
        def __str__(self):
            return str(self.data)
        
    def __init__(self):
        self.head = None
        self.tail = self.head
        self.size = 0
    
    def append(self,data):
        p = self.Node(data)
        if self.head == None:
            self.head = p
        else:
            t = self.head
            while t.next != None :
                t = t.next
            t.next = p
        self.size += 1

    def insertAfter(self, start, data):
        p = self.Node(data.data)
        q = self.head
        while q != None:
            if q == start:
                p.next = q.next
                q.next = p
                self.size += 1
                return
            q = q.next

    def deleteAfter(self, start):
        q = self.head
        while q != None and q.next != None:
            if q == start:
                p = q.next
                q.next = p.next
                p = None
                self.size -= 1
                return
            q = q.next

    def __str__(self):
        ans = []
        node = self.head
        while node:
            ans.append(str(node))
            node = node.next
        return '->'.join(ans)
    
def swap(first,second,link):
    p = link.head
    link.insertAfter(second,first)
    if first == p:
        link.head = link.head.next
    else:
        while p.next != None:
            if p.next == first:
                link.deleteAfter(p)
                pass
            p = p.next

def bubble(link):
    swapped = True
    while swapped:
        swapped = False
        current = link.head
        while current.next != None:
            if current.data > current.next.data:
                swap(current,current.next,link)
                print()
                print(f"Swapping {current.data} and {current.next.data}")
                print(f"List: {link_list}")
                swapped = True
            current = current.next

    

print("*****Bubble Sort Linked List*****")
inp = input("Enter Input: ").split(',')
link_list = LinkedList()
for item in inp:
    link_list.append(int(item))
print(f"Input List: {link_list}")
print("_______________________________________")
bubble(link_list)
print("_______________________________________")
print(f"Sorted List: {link_list}")
