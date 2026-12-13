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

    def isEmpty(self):
        return self.item == []
    
    def __str__(self):
        s='stack of items : '
        for ele in self.item:
            s += ele+' '
        return s
    
def precedence(op):
    if op == '^':
        return 3
    elif op in '*/':
        return 2
    elif op in '+-':
        return 1
    return 0
    
str = input("Enter Infix : ")
i = 0
s = Stack()
output = ''
while i < (len(str)):
    c = str[i]
    if c in '+-*/^()':
        if not s.isEmpty():
            if c == '(':
                s.push(c)
            elif c == ')':
                while not s.isEmpty() and s.peek() != '(':
                    output += s.pop()
                s.pop()
            else:
                while (not s.isEmpty() and s.peek() != '(' and
                    (precedence(c) <= precedence(s.peek()) )):
                    output += s.pop()
                s.push(c)
        else:
            s.push(c)   
    else:
        output+= c
    i+=1
while not s.isEmpty():
    output += s.pop()

print(f"Postfix : {output}")

# a+b*c-(d/e+f)*g