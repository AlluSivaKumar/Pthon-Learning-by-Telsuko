from abc import ABC, abstractmethod

class Computer(ABC):
    @abstractmethod
    def process(self):
        pass 
        #declaring a method or class called abstract method or abstract class
        #we cannot create an object of abstract class directly

class Laptop(Computer):
    def process(self):
        print("It's Running")

class WhiteBoard:
    def write(self):
        print("It's Writing")

class Programmer:
    def work(self,com):
        print("Solving Bugs")
    
com = Laptop()
com.process()

prog1 = Programmer()
prog1.work(com)