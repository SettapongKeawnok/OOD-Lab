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
    
    def removeHead(self):
        if self.head == None : return
        if self.head.next == None :
            p = self.head
            self.head = None
        else :
            p = self.head
            self.head = self.head.next
            self.size -= 1
        return p.data

    def __str__(self):
        ans = []
        node = self.head
        if self.head != None:
            while node:
                ans.append(str(node))
                node = node.next
            return ' '.join(ans)
        else:
            return "Empty"

def add_ant(ant_cmd,link):
    ant,count = ant_cmd.split(' ')
    current = link.head
    count = int(count)
    i = 1
    if current != None:
        while current.next != None:
            # ใส่มดระหว่างกลาง W
            if count > 0 and ant not in current.next.data and ant in current.data:
                count -=1
                ant_num = int(current.data[1])+1
                ant_num = ant+str(ant_num)
                link.insertAfter(current, link.Node(ant_num))
            current = current.next
        # ใส่มดท้าย A
        if count > 0 and ant in current.data and current.next == None:
            while count > 0:
                ant_num = str(ant)+ str(int(current.data[1])+1)
                link.append(ant_num)
                current = current.next
                count -= 1
    else:
        # ใส่มดตัวแรก W ตอนสร้าง Link list
        while count > 0:
            ant_num = str(ant)+ str(i)
            link.append(ant_num)
            count -= 1
            i += 1
    i = 1
    while count > 0:
        # ใส่มด A ตอนสร้าง Link list
        ant_num = str(ant)+ str(i)
        link.insertAfter(current, link.Node(ant_num))
        current = current.next
        count -= 1
        i += 1

def add_start_ant(num_all, link):
    w_ant , a_ant = num_all.split(' ')
    work = 'W '+str(w_ant)
    army = 'A '+str(a_ant)
    add_ant(work,link)
    add_ant(army,link)

def print_ant(link):
    current = link.head
    work = []
    army = []
    if current != None:
        while current != None:
            if 'W' in current.data:
                work.append(str(current.data))
            elif 'A' in current.data:
                army.append(str(current.data))
            current = current.next
    print(f"-> Remaining worker ants: {' '.join(work) if work else 'Empty'}")
    print(f"-> Remaining soldier ants: {' '.join(army) if army else 'Empty'}")

def carry_food(food, link):
    current = link.head
    temp = food
    print("Food carrying mission : ",end="")
    if link.size >= 0 and link.head != None:
        while current != None:
            if 'W' in current.data and food > 2:
                food -= 2
                print(link.removeHead(),end=" ")
            elif 'W' in current.data and food <= 2:
                food -= 2
                print(link.removeHead())
            elif 'A' in current.data and food > 5:
                food -= 5
                print(link.removeHead(),end=" ")
            elif 'A' in current.data and food <= 5:
                food -= 5
                print(link.removeHead())
            if food <= 0:
                return 0
            current = current.next
    else:
        print("Empty")
    if food <= 0:
        return 0
    else:
        if temp != food:
            print()
        print("The food load is incomplete!")
        print("Queen is angry! ! !")
        return 1

def fight(hp, link):
    current = link.head
    temp = hp
    print("Attack mission : ",end="")
    if link.size >= 0:
        while current != None:
            if 'A' in current.data and hp > 10:
                hp -= 10
                print(link.removeHead(),end=" ")
            elif 'A' in current.data and hp <= 10:
                hp -= 10
                print(link.removeHead())
            if hp <= 0:
                return
            current = current.next
        current = link.head
        while current != None:
            if 'W' in current.data and hp > 5:
                hp -= 5
                print(link.removeHead(),end=" ")
            elif 'W' in current.data and hp <= 5:
                hp -= 5
                print(link.removeHead())
            if hp <= 0:
                return
            current = current.next
    else:
        print("Empty")
    if hp <= 0:
        return False
    else:
        if temp != hp:
            print()
        print("Ant nest has fallen!")
        return True

print("***This colony is our home***")
inp = input("Enter input : ").split('/')
commands = inp[1].split(',')
link_list = LinkedList()
angry = 0
add_start_ant(inp[0],link_list)
print(f"Current Ant List: {link_list}")
print()

for cmd in commands:
    if 'A' in cmd or 'W' in cmd:
        add_ant(cmd,link_list)
    elif 'C' in cmd:
        _, food = cmd.split(' ')
        angry += carry_food(int(food),link_list)
    elif 'F' in cmd:
        _, hp = cmd.split(' ')
        if fight(int(hp),link_list):
            break
    elif 'S' in cmd:
        print_ant(link_list)
    if angry == 3:
        print("**The queen is furious! The ant colony has been destroyed**")
        break
