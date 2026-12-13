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

class Stack:
    def __init__(self, list = None):
        if list == None:
            self.item = []
        else:
            self.item = list

    def size(self):
        return len(self.item)
    
    def push(self, i):
        self.item.append(i)

    def pop(self):
        return self.item.pop()
    
    def peek(self):
        return self.item[-1]
    
    def is_empty(self):
        return self.item == []
    
    def __str__(self):
        s='stack of items : '
        for ele in self.item:
            s += ele+' '
        return s
    
def command_split(command):
    command_bit, time = command.split(':')
    if command_bit == 'P':
        time, data = time.split(' ')
    else:
        data = None
    return command_bit,time,data


commands = input("Enter input: ").split(', ')
paper_count = 3
time = 0
temp = 0
last_time = 0
no = 0
printer = Queue()
paper = Stack()
for command in commands:
    command_bit, time, data = command_split(command)
    if command_bit == 'P':
        if time == last_time:
            if no <= 3:
                if paper_count >= 1:
                    no += 1
                    temp += len(data)
                    while temp >= 5:
                        paper_count -= 1
                        temp -= 5
                    if paper_count <= 0:
                        temp = 0
                    paper.push(data)
                else:
                    print(f"[Time {time}] Error: Printer is out of paper. Please refill.")
            else:
                print(f"[Time {time}] Error: Printer buffer is full. Please try again later.")
        else:
            no = 0
            if paper_count > 0:
                temp += len(data)
                while temp >= 5:
                    paper_count -= 1
                    temp -= 5
                if paper_count <= 0:
                    temp = 0
                paper.push(data)
            else:
                print(f"[Time {time}] Error: Printer is out of paper. Please refill.")
            no += 1
        last_time = time
    elif command_bit == 'T':
        if not paper.is_empty():
            print(f"[Time {time}] You got: ",end='')
            while not paper.is_empty():
                if paper.size() > 1:
                    print(paper.pop(),end=', ')
                else:
                    print(paper.pop())
        else:
            if paper_count <= 0:
                print(f"[Time {time}] Error: Printer is out of paper. Please refill.")
            print(f"[Time {time}] You got: Nothing in tray.")

# print(no,printer.item)