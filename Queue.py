class Node:
    def __init__(self,value):
        self.value=value
        self.next=None

class Stack:
    def __init__(self):
        self.top=None

    def isEmpty(self):
        return self.top is None

    def push(self,value):
        newnode=Node(value)
        newnode.next=self.top
        self.top=newnode

class LinearQueue:
    def __init__(self):
        self.front=None
        self.rear=None

    def isEmpty(self):
        if self.front is None:
            return True
        else:
            return False

    def enqueue(self,value):
        newnode=Node(value)
        if self.rear is None:
            self.front=newnode
            self.rear=newnode
        else:
            self.rear.next=newnode
            self.rear=newnode

    def display(self):
        if self.isEmpty():
            print("Queue is Empty")
        else:
            temp=self.front
            while temp is not None:
                print(temp.data,end="->")
                temp=temp.next
            print("None")

    def dequeue(self):
        if self.isEmpty():
            print("Queue is Empty")
        else:
            print("Dequeued element",self.front.data)
            self.front=self.front.next

            if self.front is None:
                self.rear=None

    def reverseQueue(self):
        if self.isEmpty():
          print("Queue is Empty")

        s=Stack()
        while self.front is not None:
            s.push(s.front.data)
            self.front=self.front.next
        self.rear=None
        
        