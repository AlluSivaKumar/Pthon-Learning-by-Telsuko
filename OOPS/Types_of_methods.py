# INSTANCE METHODS -> Accessors and mutators , CLASS METHODS , STATIC METHODS

class Student:

    school = "Telsuko"

    def __init__(self, m1, m2, m3):
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3 

    def avg(self): # INSTANCE METHOD
        return (self.m1 + self.m2 + self.m3) / 3

    def get_m1(self):
        return self.m1
    
    def set_m1(self, value):
        self.m1 = value

    @classmethod #DECORATOR
    def info(cls): #CLASS AS CLS
        return cls.school
    
    @staticmethod #DECORATOR
    def getSchool():
        print("This is Student class .. in ABC Module")
        

s1 = Student(34, 56, 78)
s2 = Student(88, 67, 45)

print(s1.avg())
print(s2.avg())

s1.getSchool()