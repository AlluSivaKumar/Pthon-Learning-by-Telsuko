class Computer:
    def __init__(self):
        self.name = "Navin"
        self.age = 20

    def update(self): #self is a pointer either assigned to c1 or c2
        self.age =  30

    def compare(self,other):
        if self.age ==  other.age:
            return True
        else:
            return False



# SIZE OF THE OBJECT -> DEPEND ON THE NUMBER OF VARIABLES
# WHO ALLOCATES SIZE TO THE OBJEC -> CONSTRUCTOR
c1 = Computer()
c2 = Computer()

c2.age = 34

""" print(c1.name)
c1.name = "siva"
print(c1.name)

c1.update()
print(c1.age) """


""" print(id(c1))
print(id(c2)) """


#COMPARE TWO OBJECTS

""" if c1 ==  c2: #not working
    print("Same") """

if c1.compare(c2): #c1 become self and c2 become other
    print("They are same")
else:
    print("Not same")