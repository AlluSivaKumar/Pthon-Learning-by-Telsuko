#POLY - MANY  ,  MORPHISM - FORMS

#DUCK TYPING

""" class PyCharm:
    def execute(self):
        print("Compling")
        print("Running")

class Laptop:
    def code(self , ide):
        ide.execute()

class MyEditor:
    def execute(self):
        print("Spell Check")
        print("Convention Check")
        print("Compiling")
        print("Running")

ide = PyCharm()
ide1 = MyEditor()

lap1 = Laptop()
lap1.code(ide)

print()

lap1.code(ide1) """

#OPERATOR OVERLOADING

""" a = 6
b = 6

print(a + b)
print(int.__add__(a,b)) #__add__,__sub__,__mul__ """

""" class Student:

    def __init__(self, m1, m2):
        self.m1 = m1
        self.m2 = m2
    
    def __add__(self,other):
        m1 = self.m1 + other.m1
        m2 = self.m2 + other.m2
        m3 = Student(m1,m2)
        return m3

    def __gt__(self,other):
        s1 = self.m1 + self.m2
        s2 = other.m1 + other.m2
        if s1 > s2:
            return True
        else:
            return False

    def __str__(self):
        return '{} {}'.format(self.m1,self.m2)

s1 = Student(58,69)
s2 = Student(60,65)

#s3 = s1 + s2 --> Student.__add__(s1,s2)

s3 = s1 + s2
print(s3.m1)

if s1 > s2:
    print("s1 wins")
else:
    print("s2 wins")

a = 'siva'
print(a)

print(s1)
print(s2)
print(s3) """

# METHOD OVERLOADING
#Same mthod name with different number of parameters

""" class Student:
    def __init__(self,m1,m2):
        self.m1 = m1
        self.m3 = m2

    def sum(self,a=None,b=None,c=None):
        if a!=None and b!=None and c!=None:
            s = a+b+c
        elif a!=None and b!=None:
            s = a + b
        else:
            s = a
        return s

s1 = Student(58,69)
print(s1.sum(5,9)) """

# METHOD OVERRIDING
#Same mthod name with same number of parameters

class A:
    def show(self):
        print("In A show")

class B(A):
    def show(self):
        print("In Show B")


a1 = A()
a1.show()

a1 = B()
a1.show()

