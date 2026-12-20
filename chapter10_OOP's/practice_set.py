#practice set of chapter 10 OOPS    
#1st programmer class to install information of programmers working at microsoft
# class Programmer:
#     company = "Microsot"    #class variables
#     name1 = "test"
#     age1 = 0
#     def __init__(self,name, age):
#         self.name1 = name           #instance variables
#         self.age1 = age


#     def printDetails(self):
#         print(f"Name: {self.name1}, Age: {self.age1}")

# p1 = Programmer("Vineet", 22)
# p2 = Programmer("Harsh", 22)

# p1.printDetails()  
# p2.printDetails()
# print(Programmer.name1)   #ye bulaega class attribute ko to default value hii aegi obj ne kya update kiya usse koi matlab nhi

#2nd calculator class
import math
class Calculator:
    number = 1
    def __init__(self, n):
        self.number = n

    def square(self):
        sq = self.number * self.number
        print(f"Square of {self.number} is {sq}")

    def cube(self):
            cb = self.number * self.number * self.number
            print(f"Cube of {self.number} is {cb}")

    def squareRoot(self):
            sqrt = self.number ** 0.5
            print(f"Root of {self.number} is {sqrt}")
    @staticmethod
    def showNumber():
          print(Calculator.number)

c1 = Calculator(32)
# c1.square()
# c1.cube()   
# c1.squareRoot()
c1.showNumber()