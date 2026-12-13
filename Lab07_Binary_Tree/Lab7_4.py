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
            return Node(data)
        else:
            if data < root.data:
                root.left = BST._insert(root.left, data)
            else:
                root.right = BST._insert(root.right, data)
            return root
        
    def find_node(self,val):
        return BST._find_node(self.root,val)
    
    def _find_node(root,val):
        if val < root.data and root.left:
            return BST._find_node(root.left,val)
        elif val > root.data and root.right:
            return BST._find_node(root.right,val)
        elif val == root.data:
            return root

    def cut(self, data):
        parent = self.find_node(data)
        if parent.right == None and parent.left == None:
            print("Not thing change")
        else:
            if parent.right:
                parent.right = None
            else:
                if parent.left:
                    parent.left = None
                    
    def preorder(self, node,stop):
        BST._preorder(node,stop)

    def _preorder(root,text):
        if root is not None:
            if root.data > text:
                print(root.data, end = ' ')
            else:
                for i in root.data:
                    print(ord(i),end = '')
                print("",end = ' ')
            BST._preorder(root.left,text)
            BST._preorder(root.right,text)

    def inorder(self, node,stop):
        BST._inOrder(node,stop)

    def _inOrder(root,text):
        if root is not None:
            BST._inOrder(root.left,text)
            if root.data > text:
                print(root.data, end = ' ')
            else:
                for i in root.data:
                    print(ord(i),end = '')
                print("",end = ' ')
            BST._inOrder(root.right,text)

    def postorder(self, node,stop):
        BST._postOrder(node,stop)

    def _postOrder(root,text):
        if root is not None:
            BST._postOrder(root.left,text)
            BST._postOrder(root.right,text)
            if root.data > text:
                print(root.data, end = ' ')
            else:
                for i in root.data:
                    print(ord(i),end = '')
                print("",end = ' ')
            
    def printMirrorTree(self, node, level=0):
        if node != None:
            self.printMirrorTree(node.left, level + 1)
            print('     ' * level, node)
            self.printMirrorTree(node.right, level + 1)

    def printTree(self, node, level=0):
        if node != None:
            self.printTree(node.right, level + 1)
            print('     ' * level, node)
            self.printTree(node.left, level + 1)

T = BST()
print("What is this a plum tree")
first,inp = input('Enter Input : ').split('/')
first = first.split()
for i in first:
    T.append(i)
print("FIrst look of this plum tree")
T.printTree(T.root)
print("********************************************")
inp = inp.split(',')
for i in inp:
    print(i)
    if i[:2] == "AP":
        T.append(i[3:])
        T.printTree(T.root)
    elif i[:2] == "CU":
        T.cut(i[3:])
        T.printTree(T.root)
    elif i[:2] == "CH":
        print('preorder  :',end=' ')
        T.preorder(T.root,i[3:])
        print('\ninorder   :',end=' ')
        T.inorder(T.root,i[3:])
        print('\npostorder :',end=' ')
        T.postorder(T.root,i[3:])
        print()
    elif i[:2] == "MI":
        T.printMirrorTree(T.root)
    print("********************************************")
print("the last result")
T.printTree(T.root)