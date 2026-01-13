# VARIABLES ARE TWO TYPES -> INSTANCE AND CLASS(STATIC) VARIABLE
class Car:
    wheels = 4

    def __init__(self):
        self.mil = 10
        self.com = "BMW"


c1 = Car()
c2 = Car()

car.wheels = 5 #class variable

print(c1.mil, c1.com, c1.wheels)  # 10 BMW
print(c2.mil, c2.com, c2.wheels)  # BMW 10