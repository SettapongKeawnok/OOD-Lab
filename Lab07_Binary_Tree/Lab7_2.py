PSD_result = []
BSF_result = []

class Queue:
    def __init__(self, list = None):
        if list == None:
            self.item = []
        else:
            self.item = list
    
    def enqueue(self, i):
        self.item.append(i)

    def dequeue(self):
        return self.item.pop(0)
    
    def is_empty(self):
        return self.item == []
    
    def size(self):
        return len(self.item)
    
    def peek(self):
        return self.item[0]

class BST:
    class Node:
        def __init__(self, key):
            self.left = None
            self.right = None
            self.val = key
        def __repr__(self):
            return f"Node({self.val})"
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = BST._insert(self.root, key)
        return self.root
    
    def _insert(node, key):
        if node is None:
            return BST.Node(key)
        else:
            if key < node.val:
                node.left = BST._insert(node.left, key)
            else:
                node.right = BST._insert(node.right, key)
            return node

    def __str__(self):
        return self._print_tree(self.root, 0)
    
    def _print_tree(self, node, level):
        if node is None:
            return ""
        result = self._print_tree(node.right, level + 1)
        result += " " * 4 * level + f"{node.val}\n"
        result += self._print_tree(node.left, level + 1)
        return result
    
    def PSD_Order(self):
        BST._PSD_Order(self.root)

    def _PSD_Order(root):
        global PSD_result
        if root is not None:
            PSD_result.append(root.val)
            BST._PSD_Order(root.right)
            BST._PSD_Order(root.left)

    def leverOrder(self):
        q = Queue()
        q.enqueue(self.root)
        while q.is_empty() is not True :
            global BSF_result
            n = q.dequeue()
            BSF_result.append(n.val)
            if n.left is not None:
                q.enqueue(n.left)
            if n.right is not None:
                q.enqueue(n.right)
    
T = BST()
print("******BFS Pis-sa-dan******")
inp = [int(i) for i in input('Enter numbers: ').split()]
for i in inp:
    T.insert(i)
print(T)
T.PSD_Order()
T.leverOrder()
print(f"BFS: {BSF_result}")
print(f"BFS Pid-Sa-Dan: {PSD_result}")
