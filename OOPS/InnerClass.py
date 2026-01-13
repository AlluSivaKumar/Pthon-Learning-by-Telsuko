class Student:
    def __init__(self,name,rollno):
        self.name = name
        self.rollno = rollno
        self.Lap = self.Laptop()
    
    def show(self):
        print(self.name , self.rollno)
        self.Lap.show()
    

    class Laptop:
        def __init__(self):
            self.brand = 'HP'
            self.cpu = 'i5'
            self.ram = 16

        def show(self):
            print(self.brand, self.cpu, self.ram)


s1 = Student("Teja" , 101)
s2 = Student("Siva" , 142)

""" lap1 = s1.Lap
lap2 = s2.Lap """

s1.show()
""" print(lap1.brand) """
""" print(id(lap1))
print(id(lap2)) """

lap1 = Student.Laptop()
