#in simple a way of creating new class from an existing class
#parent or base class
class Employee:
    company= "Avaali"
    def showDetails(self):
        print(f"The name is {self.name} and salary is {self.salary}")

#child or derived class
class Programmer(Employee):
    company = "Publicis"        #overwritting parent class attribute
    def showlang(self):
        print(f"He is good in {self.language} and company is {self.company}")

    def showDetails(self):      #we can overwrite parent class methods also
            print(f"The name is {self.name} and salary is {self.salary} and works in {self.company}")

# e1 = Employee()
# e1.name = " Rahul"
# e1.salary = 30000
# e1.showDetails()

p1 = Programmer()
p1.name = "Vineet"
p1.salary = 40000
p1.showDetails()