class Computer:
    #we put attributes(Variales) and behaviour(Methods[Function]) in class
    def config(self): #self means object which you are passing
        print("i5, 16gb, 1TB")

""" a = 8
print(type(a)) """

com1 = Computer()
print(type(com1))

Computer.config(com1)
com1.config()

a = 5
a.bit_length()