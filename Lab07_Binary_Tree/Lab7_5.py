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
            s += ele.data+' '
        return s
    
class Node:
    def __init__(self, data,left = None,right = None):
        self.data = data
        self.left = left
        self.right = right

    def __str__(self):
        return str(self.data)

class BST:
    def __init__(self):
        self.root = None

    def append(self, data):
        self.root = BST._insert(self.root, data)
        return self.root

    def _insert(root, data):
        if root is None:
            return data
        else:
            if data < root.data:
                root.left = BST._insert(root.left, data)
            else:
                root.right = BST._insert(root.right, data)
            return root
                    
    def preorder(self):
        print("Prefix : ",end="")
        BST._preorder(self.root)

    def _preorder(root):
        if root is not None:
            print(root.data, end = '')
            BST._preorder(root.left)
            BST._preorder(root.right)

    def inorder(self):
        print("Infix : ",end="")
        BST._inOrder(self.root)

    def _inOrder(root):
        if root is not None:
            if root.data in "+-*/":
                print("(", end = '')
                BST._inOrder(root.left)
                print(root.data, end = '')
                BST._inOrder(root.right)
                print(")", end = '')
            else:
                print(root.data, end = '')

    def postorder(self):
        BST._postOrder(self.root)

    def _postOrder(root):
        if root is not None:
            BST._postOrder(root.left)
            BST._postOrder(root.right)
            print(root.data, end = ' ')

    def printTree(self, node, level=0):
        if node != None:
            self.printTree(node.right, level + 1)
            print('     ' * level, node)
            self.printTree(node.left, level + 1)

T = BST()
s = Stack()
inp = input('Enter Postfix : ')
for i in inp:
    if i not in "+-*/":
        s.push(Node(i))
    else:
        b = s.pop()
        a = s.pop()
        i = Node(i)
        i.left = a
        i.right = b
        s.push(i)
        
root = s.pop()
T.append(root)
print("Tree :")
T.printTree(root)
print("--------------------------------------------------")
T.inorder()
print()
T.preorder()
print()
# tree = T.append(i)
# T.printTree(tree)