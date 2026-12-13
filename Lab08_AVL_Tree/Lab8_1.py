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

    def add(self, data):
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
        
    
    def printTree(self, node, level = 0):
        if node != None:
            self.printTree(node.right, level + 1)
            print('     ' * level, node)
            self.printTree(node.left, level + 1)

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


print("*** Simple but more ***")
d = input("input  N node, Data, K small : ").split(",")
count_node = int(d[0])
tree = AVL()
global output
num = d[1].split()
for i in range(0,count_node):
    tree.add(num[i])
tree.inOrder()
print(output[int(d[2])-1])
