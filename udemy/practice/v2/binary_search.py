class Node:
  def __init__(self, value):
    self.value = value
    self.left = None
    self.right = None

#解答はこの下に記入

# selfは、生成されたインスタンス自身
class BinarySearchTree:
    def __init__(self, root):
       self.root = Node(root)

    def insert(self, key):
       node = self.root

       while True:
        if node.value > key:
           if node.left is None:
             node.left = Node(key)
             return
           node = node.left
           
        elif node.value <= key:
           if node.right is None:
              node.right = Node(key)
              return
           node = node.right

    def inorder(self, node):
       if node is None:
          return None
       else:
        self.inorder(node.left)
        print(node.value)
        self.inorder(node.right)

    def search(self, key):
       node = self.root
       while True:
          if node.value == key:
             print("Yes")
             return
          elif node.value > key:
            node = node.left
          else:
             node = node.right
          if node is None:
             print("no")
             return
             
            
t = BinarySearchTree(7)
t.insert(3)
t.insert(9)
t.insert(1)
t.insert(5)
# t.inorder(t.root)

t.search(3)
t.search(8)

