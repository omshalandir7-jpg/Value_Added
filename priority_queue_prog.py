class Node:
    def __init__(self,value,pr):
        self.value=value
        self.pr=pr
        self.next=None

class PQ:
    def __init__(self):
        self.front=None

    def isEmpty(self):
        if self.front is None: 
            return True 
        else: 
            return False

    def enqueue(self,newnode):
        if self.isEmpty()==True:
            self.front=newnode
            return

        else:
            if self.front.pr>newnode.pr:
                newnode.next=self.front
                self.front=newnode
                return
            else:
                temp=self.front
                while temp.next:
                    if temp.next.pr>=newnode.pr:
                        break
                    temp=temp.next
                newnode.next=temp.next
                temp.next=newnode
                return

    def dequeue(self):
        if self.isEmpty()==True:
            print("Queue is Empty")
            return
        else:
            self.front=self.front.next
            return

    def printdata(self):
        if self.isEmpty()==True:
            print("Queue is Empty")
            return
        else:
            temp=self.front
            while temp:
                print(temp.value,end=" ")
                temp=temp.next
            print()

p=PQ()
p.enqueue(Node(1,0))
p.enqueue(Node(2,5))
p.enqueue(Node(3,2))
p.enqueue(Node(4,1))
p.printdata()
