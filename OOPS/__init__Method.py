class Computer:

    def __init__(self,cpu,ram):
        #print("in init")
        self.cpu = cpu
        self.ram = ram

    def connfig(self):
        print("Config is : ", self.cpu , self.ram)  

com1  = Computer('i5',16) #object creation
com2  = Computer('i7',8)



com1.connfig()
com2.connfig()