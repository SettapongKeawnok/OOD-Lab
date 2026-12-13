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

s = Stack()
i = 0
tree = 0
inp = input('Enter Input : ').split(',')
while i < (len(inp)):
    item = inp[i]
    if 'A' in item:
        _, height = item.split()
        s.push(int(height))
    elif item == 'B':
        tree = 0
        max_h = -1 # เริ่มต้นที่ความสูงน้อยสุด
        for h in reversed(s.item): # มอง stack แบบย้อนกลับ
            if h > max_h:
                tree += 1
                max_h = h # เปลี่ยนค่า max ตามค่า h ใหม่
        print(tree)
    i += 1

#A 100,A 50,A 25,A 12,A 6,B,B,B,A 76,B,A 61,B,A 1,B,B,A 6,A 11,B