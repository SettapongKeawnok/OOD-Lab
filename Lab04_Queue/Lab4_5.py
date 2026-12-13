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
    
def queue_state():
    sub_q = main_queue.size()
    print("Queue state:",end='')
    if main_queue.is_empty():
        print(' []')
    else:
        print(' [',end='')
        for q in main_queue.item:
            if sub_q != 1:
                print(f"{q.item}",end=', ')
                sub_q -= 1
            else:
                print(f"{q.item}",end='')
        print(']')
    
print(" ***Queue of Queue of Queue of ...***")
inp = input("Enter Input : ").split(',')
main_queue = Queue() # เก็บ Queue ใหญ่
for queue in inp:
    if 'en' in queue:
        _, num = queue.split(' ')
        prefix = num[0]
        num = int(num)
        match = False
        for q in main_queue.item:
            if not main_queue.is_empty() and str(q.peek())[0] == prefix:
                match = True
                q.enqueue(num)
                break
        
        if not match:
            new_q = Queue()
            new_q.enqueue(num)
            main_queue.enqueue(new_q)
        
        print(f'Enqueued: {num}')
        queue_state()
    
    elif 'de' in queue:
        if not main_queue.is_empty() and not main_queue.peek().is_empty():
            print(f"Dequeued: {main_queue.peek().dequeue()}")
            if main_queue.peek().is_empty():
                main_queue.dequeue()
            queue_state()
        else:
            print('Queue is empty')

# en 201,en 101,en 102,en 202