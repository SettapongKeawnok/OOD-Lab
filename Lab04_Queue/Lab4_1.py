class Queue:
    def __init__(self, list = None):
        if list == None:
            self.item = []
        else:
            self.item = list
    
    def enqueue(self, i):
        print(f"Add {i} index is {self.size()}")
        self.item.append(i)

    def dequeue(self):
        print(f"Pop {self.peek()} size in queue is {self.size()-1}")
        return self.item.pop(0)
    
    def is_empty(self):
        return self.item == []
    
    def size(self):
        return len(self.item)
    
    def peek(self):
        return self.item[0]
    
inp = input("Enter Input : ").split(',')
q = Queue()
i = 0
while i < len(inp):
    item = inp[i]
    if 'E' in item:
        _, num = item.split(' ')
        q.enqueue(num)
    elif 'D' in item:
        if not q.is_empty():
            q.dequeue()
        else:
            print("-1")
    i+=1
if not q.is_empty():
    print(f"Number in Queue is :  {q.item}")
else:
    print("Empty")