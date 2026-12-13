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
    e = Stack()
    i = 0
    error = 0
    unmatched = 0
    while i < len(str):
        c = str[i]
        if c in '{[(':
            s.push(c)
        elif c in '}])':
            if s.size() > 0:
                if not match(s.peek(), c):
                    error = 1
                    unmatched += 1
                    e.push(c)
                else:
                    s.pop()
            else:
                error = 2
                e.push(c)
                unmatched += 1
        i += 1

    if s.size() > 0:
        error = 3
        unmatched += s.size()

    # print(s)
    # print(e)
    return error, c, unmatched, s


def match(open, close):
    return (open == '(' and close == ')') or \
    (open == '{' and close == '}') or \
    (open == '[' and close == ']')

str = input("Enter Input : ")
err,c,e,s = parenMatching(str)
print(e)
if err == 0:
    print('Perfect ! ! !')