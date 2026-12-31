#there are 3 types of inheritance
#1st simple inhertance ek parent and 1 child class

#2nd mutiple inhertance 1 se jada parent class
# class Coder:
#     skill = "code"
#     def write_code(self):
#         print("Hi i am coder class best in logic creation")

# class UI:
#     skill = "design"
#     talent = "Designing"
#     def design_ui(self):
#         print("Hi i am UI perfect in desiging things")

# class Programmer(Coder, UI):
#     def works(self):
#         print(f"I am programmer, i have both coding and designing skills")

# pr = Programmer()
# pr.design_ui()
# pr.write_code()
# pr.works()
# print(pr.skill)    #this print the value of skill present in Coder class not in UI class due to MRO rule
# print(Programmer.mro())  #this shows the actual order of code execution or order of searching for any attribute or vlaue or method

# 3rd: Mutilevel inhertence
class Animal():
    def tail(self):
        print("have tail")

class Dog(Animal):
    def bark(self):
        print("Can bark")

class puppy(Dog):
    def weep(self):
        self.tail() #accessing parent class methods or we can write Animal.tail()
        self.bark()
        print("can weep")

p = puppy()
p.weep()
