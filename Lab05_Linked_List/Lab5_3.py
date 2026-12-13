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
            self.tail = t.next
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
        return ' -> '.join(ans)
    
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

def reverse(link):
    current = link.head
    tail = None
    swapping = True
    while swapping:
        swapping = False
        current = link.head
        while current.next != tail:
            swap(current,current.next,link)
            print(f"{link_list}")
            current = current.next.next
            swapping = True
        tail = current
        

inp = input("input : ").split(' ')
link_list = LinkedList()
for item in inp:
    link_list.append(item)
print("Original")
print(f"{link_list}")
print()
print("Process")
reverse(link_list)
print()
print("Reverse")
print(f"{link_list}")
