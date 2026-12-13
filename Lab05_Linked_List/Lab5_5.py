class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def append(self, data):
        new_node = Node(data)
        self.size += 1
        if not self.head:
            self.head = new_node
            return
        
        tail = self.head
        while tail.next:
            tail = tail.next
        tail.next = new_node

    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" → " if current.next else "\n")
            current = current.next

    def reverse(self,start,end):
        pre , st_node, ed_node, next_node = self.cut_in_main_list(start, end) # แบ่ง Link list ออก (เอาเส้นที่จะสลับออก)
        prev = next_node
        current = st_node
        while current != next_node and current:
            temp = current.next
            current.next = prev
            prev = current
            current = temp
        if pre:
            pre.next = ed_node
        else:
            self.head = ed_node

    def cut_in_main_list(self, start, end):
        prev = None
        current = self.head
        while current != start and current:
            prev = current
            current = current.next

        next_node = end.next if end else None
        if end:
            end.next = None

        return prev, start, end, next_node

    def ant_army(self,num):
        current = self.head
        while current != None:
            start = current
            end = current
            count = 1
            while count < num and end.next:
                end = end.next
                count += 1
            next_node = end.next
            self.reverse(start,end)

            current = next_node

            count = 0
            while count < num and current:
                current = current.next
                count += 1

print(" *** Ant Army ***")
inp = input("Input : ").split(',')
num = int(inp[1])
inp = inp[0].split(' ')
link_list = LinkedList()
for item in inp:
    link_list.append(item)

print("Before : ",end="")
link_list.print_list()
link_list.ant_army(num)
print("After : ",end="")
link_list.print_list()