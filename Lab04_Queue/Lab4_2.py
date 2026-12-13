class Queue:
    def __init__(self, list = None):
        if list == None:
            self.item = []
        else:
            self.item = list
    
    def enqueue(self, i):
        # print(f"Add {i} index is {self.size()}")
        self.item.append(i)

    def dequeue(self):
        #print(f"Pop {self.peek()} size in queue is {self.size()-1}")
        return self.item.pop(0)
    
    def is_empty(self):
        return self.item == []
    
    def size(self):
        return len(self.item)
    
    def peek(self):
        return self.item[0]

group_num = 0
def group(item,q,num):
    if q.size() == int(num):
        global group_num
        group_num += 1
        print(f"Group {group_num} : ",end='')
        while q.size() > 1:
            print(q.dequeue(),end=', ')
        print(q.dequeue())
        group(item,q,num)
    else:
        if item == 'Yellow' and ('Blue' not in q.item or ('Blue' in q.item and 'Red' in q.item)):
            q.enqueue(item)
        elif item == 'Pink' and ('Green' not in q.item or ('Blue' in q.item and 'Green' in q.item)):
            q.enqueue(item)
        elif item == 'Green' and ('Pink' not in q.item or ('Blue' in q.item and 'Pink' in q.item)):
            q.enqueue(item)
        elif item == 'Blue' and ('Yellow' not in q.item or ('Yellow' in q.item and 'Red' in q.item)):
            q.enqueue(item)
        else:
            if (item == 'Yellow' or item == 'Pink' or item == 'Green' or item == 'Blue') and not q.is_empty():
                reject.enqueue(item)
            else:
                q.enqueue(item)
        # print(q.item)
        
print("***Make a group***")
inp = input("Enter input : ")
g = Queue()
reject = Queue()
i = 0
num, inp = inp.split(',')
inp += ' E'
for item in inp.split():
    group(item,g,num)

while not g.is_empty():
    if g.peek() == 'E':
        g.dequeue()
    else:
        reject.enqueue(g.dequeue())

print("Rejected : ",end='')
if reject.is_empty():
    print('None')
else:
    while reject.size() > 1:
        print(reject.dequeue(),end=', ')
    print(reject.dequeue())

# ***Make a group***
# Enter input : 3, Pink Green Yellow Blue Red Green Pink Blue Red Yellow Green
# Group 1 : Pink, Yellow, Red
# Group 2 : Green, Blue, Red
# Rejected : Green, Blue, Pink, Yellow, Green

# ***Make a group***
# Enter input : 3, Green Blue Red Pink Red Yellow
# Group 1 : Green, Blue, Red
# Group 2 : Pink, Red, Yellow
# Rejected : None

# Make a group
# Enter input : 3, Green Blue Pink Red Yellow Green Pink Blue Red Yellow Green Pink Blue Red Yellow
# Group 1 : Green, Blue, Pink
# Group 2 : Red, Yellow, Green
# Group 3 : Pink, Blue, Red
# Group 4 : Yellow, Green, Red
# Rejected : Pink, Blue, Yellow