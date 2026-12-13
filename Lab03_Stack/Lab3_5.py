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
    
def dec2bin(decnum):
    s = Stack()
    output = ''
    while decnum >= 1:
        temp = decnum % 2
        decnum = decnum // 2
        s.push(str(temp))
    
    while not s.is_empty():
        output += s.pop()

    return output

print(" ***Decimal to Binary use Stack***")

token = input("Enter decimal number : ")

print("Binary number : ",end='')

print(dec2bin(int(token)))