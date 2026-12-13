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
    
def play_game(player,num):
    while player.size() != 1:
        if num != 0:
            temp_start = player.dequeue()
            print(f"{temp_start} is the first player holding the potato")
            player.enqueue(temp_start)
        else:
            print(f"{player.peek()} is the first player holding the potato")
        for i in range(0,num-1):
            temp = player.dequeue()
            print(f"  Potato passed to: {temp}")
            player.enqueue(temp)
        data = player.dequeue()
        if num != 0:
            print(f"  Potato passed to: {data}")

        print(f"Eliminated: {data}. Remaining players: {player.item}")
    
    print()
    print(f"The winner is: {player.dequeue()}!")

print("*****Hot Potato Game*****")
inp, num = input("Enter Input: ").split('/')
q = Queue()
for item in inp.split(','):
    q.enqueue(item)
play_game(q,int(num))