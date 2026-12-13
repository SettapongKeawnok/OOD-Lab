class AVLNode:
    def __init__(self, data, left = None, right = None):
        self.data = data
        self.left = None if left is None else left
        self.right = None if right is None else right
        self.height = self.setHeight()

    def __str__(self):
        return str(self.data)
    
    def setHeight(self):
        a = self.getHeight(self.left)
        b = self.getHeight(self.right)
        self.height = 1 + max(a,b)
        return self.height
    
    def getHeight(self, node):
        return -1 if node == None else node.height
    
    def balanceValue(self):
        return int(self.getHeight(self.left)) - int(self.getHeight(self.right))
    
class AVL:
    def __init__(self):
        self.root = None

    def insert(self, data):
        self.root = self._add(self.root, data)

    def _add(self, root, data):
        if root is None:
            return AVLNode(data)
        else:
            if int(data) < int(root.data):
                root.left = self._add(root.left, data)
            else:
                root.right = self._add(root.right, data)
            root = self.rebalance(root)
            return root
            
    def leftRotage(self, x):
        y = x.left
        x.left = y.right
        y.right = x
        x.setHeight()
        y.setHeight()
        return y
    
    def rightRotage(self,x):
        y = x.right
        x.right= y.left
        y.left = x
        x.setHeight()
        y.setHeight()
        return y
        
    def rebalance(self, x):
        if x == None:
            return x
        balance = x.balanceValue()
        if balance == -2 :
            if x.right.balanceValue() == 1 :
                x.right = self.leftRotage(x.right)
            x = self.rightRotage(x)
        elif balance == 2 :
            if x.left.balanceValue() == -1:
                x.left = self.rightRotage(x.left)
            x = self.leftRotage(x)
        x.setHeight()
        return x
        
    
    def print_tree(self, node, level = 0):
        if node != None:
            self.print_tree(node.right, level + 1)
            print('    ' * level, node,sep="")
            self.print_tree(node.left, level + 1)

    def inOrder(self):
        global output
        output = []
        AVL._inOrder(self.root)
    def _inOrder(root):
        if root is not None:
            global output
            AVL._inOrder(root.left)
            output.append(root)
            AVL._inOrder(root.right)


def check_same_tree(Tree1, Tree2):
    if Tree1 and Tree2:
        if Tree1.data != Tree2.data:
            return False
        else:
            return check_same_tree(Tree1.right,Tree2.right) and check_same_tree(Tree1.left,Tree2.left)
    else:
        if not Tree1 and not Tree2:
            return True
        else:
            return False

Tree1 = AVL()

Tree2 = AVL()



Tree1_inp, Tree2_inp = (input("Enter Tree1/Tree2 : ")).split("/")

Tree1_inp = Tree1_inp.split()

Tree2_inp = Tree2_inp.split()



for data in Tree1_inp:

    Tree1.insert(int(data))



for data in Tree2_inp:

    Tree2.insert(int(data))

   

print("Tree 1")    

Tree1.print_tree(Tree1.root)



print()

print("Tree 2")

Tree2.print_tree(Tree2.root)



print()

if check_same_tree(Tree1.root, Tree2.root):

    print("Same Tree")

else:

    print("Different Tree")