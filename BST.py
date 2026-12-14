class Node :
    def __init__(self,value):
        self.right=None
        self.left=None
        self.value=value

class BST:
    def __init__(self):
        self.root=None

    def insert(self,data):
        newNode=Node(data)
        if self.root is None:
            self.root=newNode
            return
        current=self.root
        while True:
            if data <current.value:
                if current.left is None:
                    current.left=newNode
                    return
                current=current.left

            if data>current.value:
                if current.right is None:
                    current.right=newNode
                    
                    return
                current=current.right

    def inorder(self,root):
        if self.root is None:
            return
        self.inorder(root.left)
        print(root.value,end=" ")
        self.inorder(root.right)

tree=BST()
tree.insert(50)
tree.insert(25)
tree.insert(30)
tree.insert(20)
tree.insert(54)
tree.insert(52)

print(f"Sorted list in asc order{tree.inorder(tree.root)}")