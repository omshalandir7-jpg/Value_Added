# class Student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age

# class Container:
#     def __init__(self):
#         self.students=[]

#     def add_student(self,student):
#         self.students.append(student)

# s1=Student("Om",21)
# s2=Student("Amey",25)

# c=Container()
# c.add_student(s1)
# c.add_student(s2)

# print(c.students[0].age)
# print(c.students[1].age)






# class Student:
#     def __init__(self,name,rno):
#         self.name=name
#         self.rno=rno

# class Container:
#     def __init__(self):
#         self.students=[]

#     def add_student(self,student):
#         self.students.append(student)

# c1=Student("Om",23)
# c2=Student("Omkar",26)

# c=Container()
# c.add_student(c1)
# c.add_student(c2)

# print(c.students[0].rno)
# print(c.students[1].rno)




# class Student:
#     def __init__(self,name,rno):
#         self.name=name
#         self.rno=rno

# class Tuition:
#     def __init__(self):
#         self.students=[]

#     def add_student(self,student):
#         self.students.append(student)

# s1=Student("Om",72)
# s2=Student("Khris",27)

# t=Tuition()
# t.add_student(s1)
# t.add_student(s2)
# print(t.students[0].rno)
# print(t.students[1].name)


# Delegation 
#Delegation means assigning the responsibility of performing a particular task to another object.
#Instead of performing the task itself, one object asks another object to perform it.

#Composition
# Means Creating an object of one class inside another class
# It is known as HAS-A Relationship

# class Engine:
#     def start(self):
#         print("Engine started")

# class Car:
#     def __init__(self):
#         self.e=Engine()

#     def start_car(self):
#         self.e.start()

# Nano=Car()
# Nano.start_car()






# class Engine:
#     def start(self):
#         print("Engine started")

# class Car:
#     def __init__(self):
#         self.engine=Engine()

#     def start_car(self):
#         self.engine.start()

# Lamborgini=Car()
# Lamborgini.start_car()



# Getter & Setter

# class Student:
#     def __init__(self,marks):
#         self.__marks=marks

#     def get_marks(self):
#         return self.__marks

#     def set_marks(self,value):
#         if 0 <= value <=100:
#             self.__marks=value
#         else:
#             print("Invalid marks")

# s=Student(85)
# print(s.get_marks())

# s.set_marks(450)






class Student:
    def __init__(self,marks):
        self.__marks=marks

    @property
    def get_marks(self):
        return self.__marks

    @marks.setter
    def marks(self,value):
        if 0 <= value <=100:
            self.__marks=value
        else:
            print("Invalid Marks")

s=Student(85)
print(s.get_marks())

s.set_marks(89)
print(s.get_marks())