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

def parenMatching(str):
    s = Stack()
    i = 0 # index : str[i]
    error = 0
    while i < len(str):
        c = str[i]
        if c in '{[(':
            s.push(c)
        else:
            if c in '}])':
                if s.size() > 0:
                    if not match(s.pop(),c):
                        error = 1 # open & close not match
                        return error,c,i,s
                else: # empty stack
                    error = 2 # no open paren
        i += 1

    if s.size() > 0: # stack not empty
        error = 3 # open paren(s) excesses
    return error,c,i,s


def match(open, close):
    return (open == '(' and close == ')') or \
    (open == '{' and close == '}') or \
    (open == '[' and close == ']')

str = input("Enter expresion : ")
err,c,i,s = parenMatching(str)
if err == 1:
    print(str , 'Unmatch open-close ')
elif err == 2:
    print(str , 'close paren excess')
elif err == 3:
    print(str , 'open paren excess  ', s.size(),': ',end='' )
    for ele in s.item:
        print(ele,sep=' ',end = '')
    print()
else:
    print(str, 'MATCH')