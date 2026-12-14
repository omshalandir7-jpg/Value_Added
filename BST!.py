class Node:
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
            if data<current.value:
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
        if root is None:
            return 

        self.inorder(root.left)
        print(root.value,end=" ")
        self.inorder(root.right)

    def above50(self,root):
        if root is None:
            return 0

        count=0

        if  root.value > 50:
            count+=1
        return (count+self.above50(root.left)+self.above50(root.right))

    def find_min(self):
        if self.root is None:
            return 0

        current=self.root
        while current.left is not None:
            current=current.left
        return current.value

    def find_max(self):
        if self.root is None:
            return 0
        current=self.root
        while current.right is not None:
            current=current.right
        return current.value

    def search(self,score):
        current=self.root

        while current is not None:
            if score==current.value:
                return True
            elif score<current.value:
                current=current.left
            else:
                current=current.right
        return False

    def calculatesum(self,root):
        if root is None:
            return 0

        sum=root.value
        return (sum+self.calculatesum(root.left)+self.calculatesum(root.right))

    def countnodes(self,root):
        if root is None:
            return 0

        return(1+self.countnodes(root.left)+self.countnodes(root.right))

    def average(self):
        sum=self.calculatesum(self.root)
        count=self.countnodes(self.root)

        if count==0:
            return 0
        else:
            return (sum/count)


    

    

tree=BST()
tree.insert(50)
tree.insert(55)
tree.insert(40)
tree.insert(31)
tree.insert(56)
tree.insert(54)
tree.insert(42)
tree.inorder(tree.root)
print(f"\nNumber of values above 50:{tree.above50(tree.root)}")
print(f"\nMinimum number:{tree.find_min()}")
print(f"\nMaximum number:{tree.find_max()}")
print(f"\n Average of number:{tree.average()}")
print(f"\n Sum of BST:{tree.calculatesum(tree.root)}")
print(f"\n Number of nodes in BST:{tree.countnodes(tree.root)}")
print(f"\n Does 50 exist in tree :{tree.search(30)}")