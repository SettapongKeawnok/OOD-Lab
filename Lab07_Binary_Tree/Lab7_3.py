class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
    
    def __str__(self):
        return str(self.data)

class BST:
    def __init__(self):
        self.root = None

    def insert(self, data):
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
    
    def find_son(self,parent):
        return BST._PSD_Order(parent)

    def _PSD_Order(root,result = []):
        if root is not None:
            result.append(root.data)
            BST._PSD_Order(root.left,result)
            BST._PSD_Order(root.right,result)
        return result
    
    def find_node(self,val):
        return BST._find_node(self.root,val)
    
    def _find_node(root,val):
        if val < root.data and root.left:
            return BST._find_node(root.left,val)
        elif val > root.data and root.right:
            return BST._find_node(root.right,val)
        elif val == root.data:
            return root
        
    
    def printTree(self, node, level = 0):
        if node != None:
            self.printTree(node.right, level + 1)
            print('     ' * level, node)
            self.printTree(node.left, level + 1)

T = BST()
inp = input('Enter the BST values and search value: ').split(",")
st_node = int(inp[1])
input_data = [int(i) for i in inp[0].split()]
for i in input_data:
    root = T.insert(i)
parent = T.find_node(st_node)
output = T.find_son(parent)
# T.printTree(root)
print(f"Input: root = {input_data}, val = {st_node}")
print(f"Output: {output}")