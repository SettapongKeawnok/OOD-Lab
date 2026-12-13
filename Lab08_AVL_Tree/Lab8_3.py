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
            print('     ' * level, node)
            self.print_tree(node.left, level + 1)

    def max_path(self):
        global output
        output = 0
        print("Path with maximum sum: ",end="")
        AVL._max_path(self.root)
        print(" =",output)

    def _max_path(root):
        if root is not None:
            global output
            if root:
                if root.right or root.left:
                    print(root.data,end=" + ")
                else:
                    print(root.data,end="")
                output += root.data
                if root.right:
                    AVL._max_path(root.right)
                else:
                    AVL._max_path(root.left)

d = input("Enter tree nodes: ").split()
tree = AVL()
global output
for i in d:
    tree.insert(int(i))

tree.print_tree(tree.root)
print()
tree.max_path()